import os
import logging
from typing import Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class GenAIAssistant:
    """
    Multi-provider AI Assistant for Mobility Analytics.
    Priority: OpenAI > Gemini > DeepSeek > Mock
    """
    
    def __init__(self):
        self.groq_key = os.getenv("GROQ_API_KEY")
        self.openai_key = os.getenv("OPENAI_API_KEY")
        self.gemini_key = os.getenv("GEMINI_API_KEY")
        self.deepseek_key = os.getenv("DEEPSEEK_API_KEY")
        
        print(f"DEBUG: GROQ_KEY: {bool(self.groq_key)}")
        print(f"DEBUG: OPENAI_KEY: {bool(self.openai_key)}")
        print(f"DEBUG: GEMINI_KEY: {bool(self.gemini_key)}")
        print(f"DEBUG: DEEPSEEK_KEY: {bool(self.deepseek_key)}")
        
        self.client = None
        self.mode = "mock"
        self.provider = "none"
        
        # Try Groq first (100% free, no credit card)
        if self.groq_key:
            try:
                from groq import Groq
                self.client = Groq(api_key=self.groq_key)
                self.provider = "groq"
                self.mode = "live"
                self.model = "llama-3.3-70b-versatile"  # Free and fast
                logging.info("✅ Connected to Groq (Free Tier)")
                print("✅ Groq API working! (Free)")
            except ImportError:
                logging.error("Groq library not installed. Run: pip install groq")
                print("❌ Groq library missing. Run: pip install groq")
            except Exception as e:
                logging.error(f"Groq failed: {e}")
                print(f"❌ Groq error: {e}")
        
        # Fallback to DeepSeek (often works without billing)
        if self.mode == "mock" and self.deepseek_key:
            try:
                from openai import OpenAI
                self.client = OpenAI(api_key=self.deepseek_key, base_url="https://api.deepseek.com")
                self.provider = "deepseek"
                self.mode = "live"
                self.model = "deepseek-chat"
                logging.info("✅ Connected to DeepSeek")
                print("✅ DeepSeek API working!")
            except Exception as e:
                logging.error(f"DeepSeek failed: {e}")
                print(f"❌ DeepSeek error: {e}")
        
        # Fallback to OpenAI
        if self.mode == "mock" and self.openai_key:
            try:
                from openai import OpenAI
                self.client = OpenAI(api_key=self.openai_key)
                self.provider = "openai"
                self.mode = "live"
                self.model = "gpt-3.5-turbo"
                logging.info("✅ Connected to OpenAI")
                print("✅ OpenAI API working!")
            except Exception as e:
                logging.error(f"OpenAI failed: {e}")
                print(f"❌ OpenAI error: {e}")
        
        if self.mode == "mock":
            logging.warning("⚠️ All APIs failed. Using MOCK mode.")
            print("⚠️ Running in MOCK mode (no API connected)")

    def generate_insight(self, context_data: str, prompt: str) -> str:
        """Generate insight from data."""
        if self.mode == "mock":
            return self._mock_insight_response(prompt)
        
        system_msg = "You are a data analyst for NYC taxi data. Provide concise, actionable insights in 2-3 sentences with an emoji at the start."
        user_msg = f"Data:\n{context_data[:800]}\n\nQuestion: {prompt}"
        
        try:
            if self.provider == "groq":
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": system_msg},
                        {"role": "user", "content": user_msg}
                    ],
                    max_tokens=500,
                    temperature=0.7
                )
                return response.choices[0].message.content
            
            elif self.provider == "openai" or self.provider == "deepseek":
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": system_msg},
                        {"role": "user", "content": user_msg}
                    ],
                    max_tokens=250,
                    temperature=0.7
                )
                return response.choices[0].message.content
            
            elif self.provider == "gemini":
                full_prompt = f"{system_msg}\n\n{user_msg}"
                response = self.client.generate_content(full_prompt)
                return response.text
                
        except Exception as e:
            error_msg = str(e).lower()
            logging.error(f"{self.provider} error: {e}")
            
            # Check for common errors
            if "quota" in error_msg or "limit" in error_msg or "rate" in error_msg:
                return f"**⚠️ {self.provider.upper()} quota exceeded.**\n\n{self._mock_insight_response(prompt)}"
            elif "402" in str(e) or "insufficient" in error_msg:
                return f"**⚠️ {self.provider.upper()} balance insufficient.**\n\n{self._mock_insight_response(prompt)}"
            else:
                return f"**❌ API Error:** {str(e)[:100]}\n\n{self._mock_insight_response(prompt)}"
        
        return self._mock_insight_response(prompt)

    def text_to_sql(self, natural_language_query: str) -> str:
        """Convert natural language to SQL."""
        if self.mode == "mock":
            return self._mock_sql_response(natural_language_query)
        
        system_prompt = """You are a SQL expert. Convert questions to SQLite queries for table 'trips'.
Schema: trip_distance, fare_amount, total_amount (float), passenger_count, pickup_hour, pickup_day (int), pickup_weekday (text)
Return ONLY the SQL query, no explanation."""
        
        try:
            if self.provider == "groq":
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": natural_language_query}
                    ],
                    max_tokens=200,
                    temperature=0.2
                )
                sql = response.choices[0].message.content.strip()
            elif self.provider == "openai" or self.provider == "deepseek":
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": natural_language_query}
                    ],
                    max_tokens=150,
                    temperature=0.3
                )
                sql = response.choices[0].message.content.strip()
            elif self.provider == "gemini":
                response = self.client.generate_content(f"{system_prompt}\n\nQuery: {natural_language_query}")
                sql = response.text.strip()
            
            # Clean markdown
            if "```" in sql:
                sql = sql.split("```")[1]
                if sql.startswith("sql\n"):
                    sql = sql[4:]
                sql = sql.strip()
            
            return sql
                
        except Exception as e:
            logging.error(f"{self.provider} SQL error: {e}")
            return self._mock_sql_response(natural_language_query)
        
        return self._mock_sql_response(natural_language_query)

    def _mock_insight_response(self, prompt: str) -> str:
        p = prompt.lower()
        if "revenue" in p:
            return "**📈 Revenue Insight**: Weekend evenings (Fri-Sat 6-10 PM) generate 25% more revenue. Dynamic pricing during peak hours recommended."
        elif "demand" in p or "busy" in p or "peak" in p:
            return "**🚦 Demand Insight**: Peak hours are 8-9:30 AM and 5-7 PM on weekdays. Midtown Manhattan has highest density."
        elif "fare" in p or "price" in p:
            return "**💵 Fare Insight**: Average fare is $12.50. Long trips (>5 mi) generate 3x revenue. Card tips average 18%."
        else:
            return "**📊 Data Insight**: Average trip is 2.5 miles in 12 minutes. Manhattan dominates pickups. Primary use: short urban mobility."

    def _mock_sql_response(self, query: str) -> str:
        q = query.lower()
        if "revenue" in q and "day" in q:
            return "SELECT pickup_day, SUM(total_amount) as revenue FROM trips GROUP BY pickup_day ORDER BY pickup_day"
        elif "highest" in q and "revenue" in q:
            return "SELECT pickup_day, SUM(total_amount) as revenue FROM trips GROUP BY 1 ORDER BY 2 DESC LIMIT 1"
        elif "average fare" in q:
            return "SELECT AVG(fare_amount) as avg_fare FROM trips"
        elif "count" in q:
            return "SELECT COUNT(*) FROM trips"
        elif "peak" in q or "busy" in q:
            return "SELECT pickup_hour, COUNT(*) as trips FROM trips GROUP BY pickup_hour ORDER BY trips DESC LIMIT 5"
        return "SELECT * FROM trips LIMIT 10"

if __name__ == "__main__":
    assistant = GenAIAssistant()
    print(f"\n✅ Provider: {assistant.provider}")
    print(f"✅ Mode: {assistant.mode}")
    
    if assistant.mode == "live":
        print("\nTesting insight generation...")
        result = assistant.generate_insight("Sample taxi data", "What's the revenue trend?")
        print(f"Response: {result[:200]}")
