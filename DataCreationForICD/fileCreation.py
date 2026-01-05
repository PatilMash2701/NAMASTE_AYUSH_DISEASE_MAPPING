import pandas as pd
import re
import os

def extract_synonyms(synonyms_text):
    """Extract individual synonyms from the Synonyms column"""
    if pd.isna(synonyms_text) or not str(synonyms_text).strip():
        return []
    
    # Split by (letter) pattern and keep only the text after the closing parenthesis
    pattern = r'\([a-z]\)\s*([^\(\)]+)'
    matches = re.findall(pattern, str(synonyms_text))
    
    # Clean up each match (remove extra spaces, commas, etc.)
    cleaned_matches = [m.strip(' ,;.') for m in matches if m.strip()]
    return cleaned_matches

def clean_disease_name(name):
    """Clean up the disease name by removing leading/trailing dashes and spaces"""
    if pd.isna(name):
        return 'Unknown'
    # Remove leading/trailing dashes and spaces
    return re.sub(r'^[- ]+', '', str(name).strip())

def create_synonym_sentences(row):
    """Create sentences in the required format"""
    name = clean_disease_name(row.get('Name', ''))
    synonyms = extract_synonyms(row.get('Synonyms', ''))
    
    if not synonyms:
        return None
    
    # Create the sentence
    synonyms_str = ', '.join(synonyms)
    return f"{name} is disease same as or synonym with {synonyms_str}"

def main():
    try:
        # File paths
        input_file = 'icd_with_synonyms_and_problems.xlsx'
        output_file = 'icd_synonym_sentences.csv'
        
        print(f"Reading file: {input_file}")
        
        # Print available sheets in the Excel file
        excel_file = pd.ExcelFile(input_file)
        print(f"Available sheets: {excel_file.sheet_names}")
        
        # Read the first sheet by default, or specify the sheet name if needed
        df = pd.read_excel(input_file, sheet_name=excel_file.sheet_names[0])
        
        # Print column names and first few rows for debugging
        print("\nColumns in the file:")
        print(df.columns.tolist())
        
        print("\nFirst few rows of data:")
        print(df.head(3).to_string())
        
        # Create sentences
        print("\nProcessing synonyms and creating sentences...")
        sentences = []
        total_rows = len(df)
        rows_without_synonyms = 0
        
        for idx, row in df.iterrows():
            # Print progress for every 100 rows
            if idx % 100 == 0:
                print(f"Processing row {idx+1}/{total_rows}...")
                
            sentence = create_synonym_sentences(row)
            if sentence:
                sentences.append(sentence)
            else:
                rows_without_synonyms += 1
        
        # Print summary
        print(f"\nProcessing complete!")
        print(f"Total rows processed: {total_rows}")
        print(f"Rows with valid synonyms: {len(sentences)}")
        print(f"Rows without valid synonyms: {rows_without_synonyms}")
        
        # Create DataFrame and save to CSV if we have sentences
        if sentences:
            output_df = pd.DataFrame({'sentence': sentences})
            output_df.to_csv(output_file, index=False, encoding='utf-8')
            print(f"\nSuccessfully created {output_file} with {len(sentences)} sentences")
            
            # Print sample sentences
            print("\nSample sentences:")
            for i, sent in enumerate(sentences[:5], 1):
                print(f"{i}. {sent}")
        else:
            print("\nNo valid sentences were created. Please check the input file format.")
            
    except Exception as e:
        print(f"\nError: {str(e)}")
        print("\nAvailable files in current directory:")
        for f in os.listdir('.'):
            print(f"- {f}")

if __name__ == "__main__":
    main()