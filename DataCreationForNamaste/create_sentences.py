import pandas as pd
import os

def _find_col(df, keys):
    keys = [k.lower() for k in keys]
    for col in df.columns:
        if col.strip().lower() in keys:
            return col 
    return None 



def _concat_terms(row, cols):
    vals= []
    for c in cols:
        v= str(row.get(c,'') or '').strip()
        if v and v not in vals:
            vals.append(v)
    return ' | '.join(vals)



siddha_df = pd.read_excel('NATIONAL SIDDHA MORBIDITY CODES.xls')
unani_df = pd.read_excel('NATIONAL UNANI MORBIDITY CODES.xls')
ayurveda_df = pd.read_excel('NATIONAL AYURVEDA MORBIDITY CODES (1).xls')



def standardize(df):
    code_col = _find_col(df, ['namc_code','numc_code'])
    term_cols_candidates = []
    for k in ['namc_term','numc_term','namc_term_diacritical']:
        c = _find_col(df, [k])
        if c and c not in term_cols_candidates:
            term_cols_candidates.append(c)
    short_col = _find_col(df, ['short_definition'])
    long_col = _find_col(df, ['long_definition'])
    for c in (term_cols_candidates + [code_col ,short_col,long_col]):
        if c:
            df[c] = df[c].fillna('').astype(str)
    df['NAMC_CODE'] = df[code_col].astype(str).str.strip() if code_col else ''
    df['NAMC_TERM'] = df.apply(lambda r: _concat_terms(r, term_cols_candidates), axis=1)
    df['Short_definition'] = df[short_col].fillna('').astype(str) if short_col else ''
    df['Long_definition'] = df[long_col].fillna('').astype(str) if long_col else ''
    return df[['NAMC_CODE','NAMC_TERM','Short_definition','Long_definition']]



s1 = standardize(siddha_df)
s2 = standardize(unani_df)
s3 = standardize(ayurveda_df)



namaste_data = pd.concat([s1, s2, s3], ignore_index=True)
namaste_data.to_csv('namaste_data.csv', index=False)
print("First 10 rows of the combined data:")
print(namaste_data.head(10))

import pandas as pd

# Read the combined data
df = pd.read_csv('namaste_data.csv')

# Create the sentence for each row
df['sentence'] = df.apply(
    lambda row: f"{row['NAMC_TERM']} is a disease characterized by {row['Short_definition']} {row['Long_definition']}",
    axis=1
)

# Clean up the sentence (remove multiple spaces and strip whitespace)
df['sentence'] = df['sentence'].str.replace('\s+', ' ').str.strip()

# Save to a new CSV file
df[['sentence']].to_csv('disease_sentences.csv', index=False, encoding='utf-8')

print("Successfully created disease_sentences.csv")
print("\nSample sentences:")
print(df['sentence'].head().to_string(index=False))