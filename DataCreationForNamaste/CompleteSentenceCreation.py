import pandas as pd
import os

try:
    # Print current working directory
    print(f"Current working directory: {os.getcwd()}")
    
    # Check if input file exists
    input_file = 'namaste_data.csv'
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"Input file '{input_file}' not found in {os.getcwd()}")
    
    print(f"Reading file: {input_file}")
    
    # Read the CSV file with explicit encoding
    df = pd.read_csv(input_file, encoding='utf-8')
    print(f"Successfully read {len(df)} rows")
    
    # Check if required columns exist
    required_columns = ['NAMC_TERM', 'Short_definition', 'Long_definition']
    missing_columns = [col for col in required_columns if col not in df.columns]
    
    if missing_columns:
        raise ValueError(f"Missing required columns: {', '.join(missing_columns)}")
    
    # Fill NaN values with empty string and replace any remaining 'nan' strings
    df = df.fillna('')
    df = df.replace('nan', '')
    
    # Create sentences
    print("Creating sentences...")
    df['sentence'] = df.apply(
        lambda row: f"{row['NAMC_TERM']} is a disease characterized by {row['Short_definition']} {row['Long_definition']}",
        axis=1
    )
    
    # Clean up the sentences
    df['sentence'] = df['sentence'].str.replace('\s+', ' ', regex=True).str.strip()
    # Replace any remaining 'nan' with empty string
    df['sentence'] = df['sentence'].str.replace(' nan', '')
    
    # Save to CSV
    output_file = 'disease_sentences.csv'
    df[['sentence']].to_csv(output_file, index=False, encoding='utf-8')
    
    # Print success message and sample sentences
    print(f"\nSuccessfully created {output_file}")
    print("\nSample sentences:")
    for i, sent in enumerate(df['sentence'].head(5), 1):
        print(f"{i}. {sent[:150]}..." if len(sent) > 150 else f"{i}. {sent}")
        
except Exception as e:
    print(f"\nError: {str(e)}")
    print("\nAvailable files in current directory:")
    for f in os.listdir('.'):
        print(f"- {f}")
    
    if 'df' in locals():
        print("\nDataFrame columns:", df.columns.tolist())
        print("\nFirst few rows of data:")
        print(df.head(2).to_string())