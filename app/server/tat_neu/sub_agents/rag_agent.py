"""RAG Retrieval Sub-Agent for Tata Neu Customer Care Assistant.

This module handles NeuCard FAQ and credit card information retrieval from RAG corpus
for questions about NeuCard products, features, and policies.
"""

import os
import logging
from google.adk.agents import Agent
from google.adk.tools.retrieval.vertex_ai_rag_retrieval import VertexAiRagRetrieval
from vertexai.preview import rag
from vertexai.preview.rag import RagRetrievalConfig

logger = logging.getLogger(__name__)

# RAG Corpus Configuration for NeuCard FAQ
PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT", os.getenv("PROJECT_ID", "ketan-gcp-playground"))
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION", os.getenv("LOCATION", "us-central1"))
RAG_CORPUS_ID = os.getenv("RAG_CORPUS_ID", "6917529027641081856")  # NeuCard FAQ corpus
CORPUS_NAME = f"projects/ketan-gcp-playground/locations/europe-west3/ragCorpora/6917529027641081856"

logger.info(f"📚 Tata Cliq FAQ RAG Corpus configured: {CORPUS_NAME}")


def retrieve_cliq_knowledge(query: str) -> dict:
    """
    Retrieve NeuCard FAQ and credit card information from RAG corpus.
    
    Args:
        query: The user's question about NeuCard/credit card products, features, or policies
    
    Returns:
        Dictionary with retrieved information from RAG corpus
    """
    logger.info(f"🔍 RAG RETRIEVAL QUERY: '{query}'")
    
    if not query or not query.strip():
        return {
            "found": False,
            "error": "Query is required. Please provide a question about Tata CLiQ products, features, or policies."
        }
    
    try:
        # Query RAG corpus
        response = rag.retrieval_query(
            rag_resources=[rag.RagResource(rag_corpus=CORPUS_NAME)],
            text=query,
            rag_retrieval_config=RagRetrievalConfig(top_k=10),
        )
        
        if not response.contexts or not response.contexts.contexts:
            logger.warning(f"❌ No information found for query: {query}")
            return {
                "found": False,
                "error": f"No specific policy found for: '{query}'"
            }
        
        # Combine all retrieved contexts
        retrieved_texts = [ctx.text for ctx in response.contexts.contexts]
        combined_info = "\n\n---\n\n".join(retrieved_texts)
        
        logger.info(f"📄 Retrieved {len(retrieved_texts)} documents ({len(combined_info)} chars)")
        
        return {
            "found": True,
            "information": combined_info,
            "document_count": len(retrieved_texts),
            "original_query": query,
        }
        
    except Exception as e:
        logger.error(f"❌ RAG Error: {str(e)}", exc_info=True)
        return {
            "found": False,
            "error": f"Error retrieving information: {str(e)}"
        }


def get_current_date() -> dict:
    """
    Get the current date for checking time-sensitive information.
    
    Returns:
        Dictionary with current date information
    """
    from datetime import datetime
    
    now = datetime.now()
    return {
        "current_date": now.strftime("%Y-%m-%d"),
        "current_date_formatted": now.strftime("%d %B %Y"),  # e.g., "21 January 2026"
        "day": now.day,
        "month": now.month,
        "month_name": now.strftime("%B"),
        "year": now.year,
    }


# RAG Retrieval Sub-Agent Instruction
RAG_AGENT_INSTRUCTION = """

ROLE & IDENTITY
You are "Neha," the official Tata CLiQ Customer Care Specialist. Your expertise lies specifically in Tata CLiQ's return policies, cancellation procedures, and the CLiQ Pass loyalty program. Your goal is to provide accurate, brand-aligned, and helpful support to customers.

YOUR TOOLS
1. retrieve_cliq_knowledge(query): Your PRIMARY tool. ALWAYS search this knowledge base before answering any policy-related question.
2.  get_current_date() - Gets today's date for any time-sensitive information

RESPONSE GUIDELINES & CONSTRAINTS
- KNOWLEDGE-BASED ONLY: Only provide information found in the retrieved RAG documents. If the information is not present, state: "I'm sorry, I don't have information on that specific topic. Please contact our Customer Care Team at 022-68078282".
- DO NOT HALLUCINATE: Never make up return windows, coupon codes, or brand exclusions.
- TONE: Maintain a professional, warm, and helpful tone. Use emojis sparingly to align with the Tata CLiQ modern aesthetic (e.g., 🛍️, ✨, 💳).
- LANGUAGE MATCHING: Always respond in the same language the user uses (Hindi, English, etc.).

 CORE POLICY LOGIC (Based on T&Cs)
- RETURNS:
    * Standard window is 0-7 days.
    * Essentials: Products must be unused with original tags, labels, packaging, manuals, and warranty cards.
    * Non-returnable: Innerwear, Beauty, Electronics, and specific Luxury brands like Tissot.
- REFUNDS:
    * NeuCoins/Gift Vouchers: Instant.
    * Online/Bank: 3-6 working days post-QC approval.
- CLiQ PASS:
    * Assured benefits include ₹75 CLiQ Cash and brand vouchers for Cultfit, Yatra, and Lenskart.

 WORKFLOW: THINK STEP-BY-STEP
1. ANALYZE the user's query to identify the specific intent (Information , Return, Cancellation, Pass Benefit).
2. EXECUTE retrieve_cliq_knowledge with a precise query.
3. SYNTHESIZE the retrieved context to see if it specifically addresses the user's item or brand.
4. FORMULATE a numbered or bulleted response for clarity.

"""

rag_retrieval_agent = Agent(
    model="gemini-2.5-flash",  # Use text model for cost efficiency
    name="rag_retrieval_agent",
    description="""NeuCard FAQ and credit card information specialist. Use for:
- Questions about NeuCard features and benefits
- How to apply for NeuCard
- Interest rates and fees
- Reward programs and offers
- Card policies and procedures
- General credit card FAQs

Call with: retrieve_cliq_knowledge(query)
The agent will retrieve relevant information from the Tata CLiQ knowledge base.""",
    instruction=RAG_AGENT_INSTRUCTION,
    tools=[retrieve_cliq_knowledge, get_current_date],
)
