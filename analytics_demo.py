"""
Urban Mobility Analytics - Python OOP Demo Script
==================================================
This script demonstrates the analytics capabilities
without the Streamlit UI for showcase purposes.
"""

import pandas as pd
import numpy as np
from mobility_analytics import MobilityDataAnalyzer
from database_manager import MobilityDBManager
from genai_assistant import GenAIAssistant

def main():
    print("=" * 60)
    print("🚕 Urban Mobility Analytics - Demo Script")
    print("=" * 60)
    
    # 1. Load and Process Data
    print("\n📊 Step 1: Loading and Processing Data...")
    dataset_path = r"c:\Users\HarshKumar\OneDrive - Blend 360\dataset\yellow_tripdata_2016-01.csv"
    
    analyzer = MobilityDataAnalyzer(dataset_path)
    analyzer.load_data(nrows=10000)  # Use smaller sample for demo
    analyzer.clean_data()
    analyzer.feature_engineering()
    
    print(f"   ✅ Loaded {len(analyzer.data):,} records")
    print(f"   ✅ Columns: {list(analyzer.data.columns)[:5]}...")
    
    # 2. Show KPIs
    print("\n📈 Step 2: Key Performance Indicators")
    df = analyzer.data
    print(f"   💰 Total Revenue: ${df['total_amount'].sum():,.2f}")
    print(f"   🚕 Total Trips: {len(df):,}")
    print(f"   💵 Average Fare: ${df['fare_amount'].mean():.2f}")
    print(f"   📍 Average Distance: {df['trip_distance'].mean():.2f} miles")
    
    # 3. SQL Analytics
    print("\n🗃️ Step 3: SQL Analytics")
    db = MobilityDBManager()
    db.ingest_data(analyzer)
    
    # Hourly demand
    hourly = db.get_hourly_demand()
    peak_hour = hourly.loc[hourly['trip_count'].idxmax(), 'pickup_hour']
    print(f"   🕐 Peak Hour: {int(peak_hour)}:00")
    
    # Daily revenue
    daily = db.get_revenue_trends()
    best_day = daily.loc[daily['total_revenue'].idxmax(), 'pickup_day']
    print(f"   📅 Best Revenue Day: Day {int(best_day)}")
    
    # 4. AI Integration
    print("\n🤖 Step 4: AI Assistant")
    ai = GenAIAssistant()
    print(f"   Provider: {ai.provider}")
    print(f"   Mode: {ai.mode}")
    
    if ai.mode == "live":
        print("\n   💬 Testing AI Query...")
        insight = ai.generate_insight("Sample taxi data", "What's the revenue trend?")
        print(f"   Response: {insight[:150]}...")
    
    print("\n" + "=" * 60)
    print("✅ Demo Complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()
