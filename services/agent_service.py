import os
from crewai import Agent, Task, Crew, Process, LLM
from crewai.tools import tool
from crewai.knowledge.source.string_knowledge_source import StringKnowledgeSource
import agentops
from core.config import settings
from models.schemas import (
    SuggestedSearchQueries, AllSearchResults, AllExtractedProducts,
    SignleSearchResult, SingleExtractedProduct
)
from .search_service import search_service
from .scraping_service import scraping_service

class AgentService:
    def __init__(self):
        self.llm = LLM(model=settings.LLM_MODEL, base_url=settings.OLLAMA_BASE_URL, temperature=0)
        
        agentops.init(
            api_key=settings.AGENTOPS_API_KEY,
            skip_auto_end_session=True
        )

    @tool
    def search_engine_tool(query: str):
        """Useful for search-based queries. Use this to find current information about any query related pages using a search engine"""
        return search_service.search(query)

    @tool
    def web_scraping_tool(page_url: str):
        """An AI Tool to help an agent to scrape a web page"""
        return scraping_service.smart_scrape(page_url)

    def create_crew(self, analysis_request):
        about_company = "Asta is a company that provides AI solutions to help websites refine their search and recommendation systems."
        company_context = StringKnowledgeSource(content=about_company)

        # 1. Search Queries Recommendation Agent
        search_queries_agent = Agent(
            role="Search Queries Recommendation Agent",
            goal="To provide a list of suggested search queries for products.",
            backstory="Experienced market researcher specializing in finding the best deals for companies.",
            llm=self.llm,
            verbose=True
        )

        search_queries_task = Task(
            description=f"Generate {analysis_request.no_keywords} search queries for {analysis_request.product_name} in {analysis_request.country_name} for these websites: {analysis_request.websites_list}. Language: {analysis_request.language}.",
            expected_output="A JSON object containing a list of suggested search queries.",
            output_json=SuggestedSearchQueries,
            agent=search_queries_agent
        )

        # 2. Search Engine Agent
        search_engine_agent = Agent(
            role="Search Engine Agent",
            goal="To search for products based on the suggested search query",
            backstory="Expert at navigating search engines and identifying relevant product pages.",
            llm=self.llm,
            tools=[self.search_engine_tool],
            verbose=True
        )

        search_engine_task = Task(
            description=f"Search for products based on the queries. Ignore results with score less than {analysis_request.score_th}.",
            expected_output="A JSON object containing the search results.",
            output_json=AllSearchResults,
            agent=search_engine_agent,
            context=[search_queries_task]
        )

        # 3. Web Scraping Agent
        scraping_agent = Agent(
            role="Web scraping agent",
            goal="To extract details from any website",
            backstory="Specialist in structured data extraction from ecommerce websites.",
            llm=self.llm,
            tools=[self.web_scraping_tool],
            verbose=True
        )

        scraping_task = Task(
            description=f"Extract details for the top {analysis_request.top_recommendations_no} products.",
            expected_output="A JSON object containing products details",
            output_json=AllExtractedProducts,
            agent=scraping_agent,
            context=[search_engine_task]
        )

        # 4. Procurement Report Author Agent
        report_agent = Agent(
            role="Procurement Report Author Agent",
            goal="To generate a professional HTML page for the procurement report",
            backstory="Professional technical writer and data analyst.",
            llm=self.llm,
            verbose=True
        )

        report_task = Task(
            description="Generate a professional HTML page for the procurement report using Bootstrap CSS.",
            expected_output="A professional HTML page for the procurement report.",
            output_file=os.path.join(settings.OUTPUT_DIR, "latest_report.html"),
            agent=report_agent,
            context=[scraping_task]
        )

        return Crew(
            agents=[search_queries_agent, search_engine_agent, scraping_agent, report_agent],
            tasks=[search_queries_task, search_engine_task, scraping_task, report_task],
            process=Process.sequential,
            knowledge_sources=[company_context]
        )

    def run_analysis(self, analysis_request):
        crew = self.create_crew(analysis_request)
        result = crew.kickoff()
        return result

agent_service = AgentService()
