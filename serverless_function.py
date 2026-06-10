#!/usr/bin/env python3
"""
Simplified Serverless Function - No Azure SDK dependencies
Uses direct HTTP requests to Azurite
"""

import pandas as pd
import json
import os
import requests
from datetime import datetime

# Azurite settings
AZURITE_HOST = "http://127.0.0.1:10000"
ACCOUNT_NAME = "devstoreaccount1"
CONTAINER_NAME = "diet-datasets"
BLOB_NAME = "All_Diets.csv"
RESULTS_FILE = "simulated_nosql/results.json"

def upload_csv_to_azurite():
    """Upload CSV using HTTP PUT request"""
    print("\n" + "="*50)
    print("UPLOADING CSV TO AZURITE")
    print("="*50)
    
    # Create container first
    container_url = f"{AZURITE_HOST}/{ACCOUNT_NAME}/{CONTAINER_NAME}"
    container_headers = {"x-ms-version": "2019-12-12"}
    
    # Try to create container (ignore if exists)
    try:
        requests.put(container_url + "?restype=container", headers=container_headers)
        print(f"✅ Container '{CONTAINER_NAME}' ready")
    except:
        print(f"📦 Container '{CONTAINER_NAME}' already exists")
    
    # Upload the CSV file
    blob_url = f"{AZURITE_HOST}/{ACCOUNT_NAME}/{CONTAINER_NAME}/{BLOB_NAME}"
    
    with open('All_Diets.csv', 'rb') as f:
        response = requests.put(blob_url, data=f, headers=container_headers)
    
    if response.status_code in [200, 201]:
        print(f"✅ Uploaded '{BLOB_NAME}' to Azurite")
        return True
    else:
        print(f"❌ Upload failed: {response.status_code}")
        return False

def process_nutritional_data():
    """Process the data and save results"""
    print("\n" + "="*50)
    print("PROCESSING NUTRITIONAL DATA")
    print(f"Started at: {datetime.now()}")
    print("="*50)
    
    # Read CSV directly from local file (since we're simulating)
    # In a real serverless function, this would come from blob storage
    print(f"\n📖 Reading All_Diets.csv...")
    df = pd.read_csv('All_Diets.csv')
    print(f"✅ Loaded {len(df)} recipes")
    
    # Clean data
    nutrition_cols = ['Protein(g)', 'Carbs(g)', 'Fat(g)']
    df[nutrition_cols] = df[nutrition_cols].fillna(0)
    
    # Calculate insights
    print("\n📊 Calculating nutritional insights...")
    avg_macros = df.groupby('Diet_type')[['Protein(g)', 'Carbs(g)', 'Fat(g)']].mean()
    
    # Find top protein recipe overall
    top_recipe = df.loc[df['Protein(g)'].idxmax()]
    
    # Create results dictionary
    results = {
        "timestamp": datetime.now().isoformat(),
        "total_recipes": len(df),
        "average_macronutrients_by_diet": avg_macros.round(2).to_dict(),
        "highest_protein_recipe": {
            "name": str(top_recipe['Recipe_name']),
            "diet": str(top_recipe['Diet_type']),
            "protein_g": float(top_recipe['Protein(g)']),
            "cuisine": str(top_recipe['Cuisine_type'])
        },
        "diet_types": df['Diet_type'].unique().tolist(),
        "cuisine_types": int(df['Cuisine_type'].nunique()),
        "protein_vs_fat_correlation": float(df['Protein(g)'].corr(df['Fat(g)']))
    }
    
    # Save results to simulated NoSQL (JSON file)
    print(f"\n💾 Saving results to {RESULTS_FILE}...")
    os.makedirs(os.path.dirname(RESULTS_FILE), exist_ok=True)
    with open(RESULTS_FILE, 'w') as f:
        json.dump(results, f, indent=2)
    print(f"✅ Results saved to {RESULTS_FILE}")
    
    # Display summary
    print("\n" + "="*50)
    print("RESULTS SUMMARY")
    print("="*50)
    print(f"📊 Total recipes processed: {results['total_recipes']}")
    print(f"🍽️ Diet types found: {', '.join(results['diet_types'])}")
    print(f"🌍 Unique cuisines: {results['cuisine_types']}")
    print(f"🏆 Highest protein recipe: {results['highest_protein_recipe']['name'][:50]}...")
    print(f"   - {results['highest_protein_recipe']['protein_g']:.0f}g protein")
    print(f"   - Diet: {results['highest_protein_recipe']['diet']}")
    print(f"📈 Protein-Fat correlation: {results['protein_vs_fat_correlation']:.2f}")
    
    print("\n📋 Average macronutrients by diet:")
    for diet, macros in avg_macros.round(2).iterrows():
        print(f"   {diet}: Protein={macros['Protein(g)']}g, Carbs={macros['Carbs(g)']}g, Fat={macros['Fat(g)']}g")
    
    print(f"\n✅ Processing completed at: {datetime.now()}")
    print("="*50)
    
    return results

def main():
    """Main function"""
    print("🚀 NUTRITIONAL DATA PROCESSING - SERVERLESS SIMULATION")
    print("Using simplified approach with Azurite")
    
    # Try to upload to Azurite (optional - for simulation)
    try:
        upload_csv_to_azurite()
    except Exception as e:
        print(f"⚠️ Azurite upload skipped (using local file): {str(e)[:50]}")
    
    # Process the data
    results = process_nutritional_data()
    
    print("\n✨ Serverless simulation complete!")
    print(f"   Results stored in: {RESULTS_FILE}")

if __name__ == "__main__":
    main()
