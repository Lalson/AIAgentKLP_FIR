"""
Create sample Malayalam FIR dataset for fine-tuning
"""

import pandas as pd

# Sample Malayalam FIR data with translations
MALAYALAM_FIR_DATA = [
    # Theft cases
    {
        "malayalam": "ഒരു വ്യക്തി റിപ്പോർട്ട് ചെയ്തത് അവരുടെ മൊബൈൽ ഫോൺ ഒരു ക്രൗഡഡ് ബസ്സിൽ യാത്ര ചെയ്യുമ്പോൾ അവരുടെ പോക്കറ്റിൽ നിന്ന് മോഷണം ചെയ്യപ്പെട്ടതായാണ്.",
        "english": "A person reported that their mobile phone was stolen from their pocket while traveling in a crowded bus.",
        "label": "theft"
    },
    {
        "malayalam": "പരാതിക്കാരൻ പറഞ്ഞത് അജ്ഞാതനായ ഒരു വ്യക്തി അവർ തെരുവിൽ നടക്കുമ്പോൾ അവരുടെ സ്വർണ്ണ ചങ്ങല പിടിച്ചു വലിച്ചെടുത്തതായാണ്.",
        "english": "The complainant stated that an unknown person snatched their gold chain while they were walking on the street.",
        "label": "theft"
    },
    {
        "malayalam": "ആരോ വീട്ടിൽ കയറി കുടുംബം വിട്ടു പോയ സമയത്ത് ആഭരണങ്ങളും പണവും മോഷണം ചെയ്തു.",
        "english": "Someone broke into the house and stole jewelry and cash while the family was away.",
        "label": "theft"
    },
    
    # Assault cases
    {
        "malayalam": "രണ്ട് വ്യക്തികൾ ലോക്കൽ ബാറിൽ ഒരു ശാരീരിക ഘർഷണത്തിൽ ഏർപ്പെട്ടു, ഇത് പരിക്കുകൾക്ക് കാരണമായി.",
        "english": "Two individuals were involved in a physical altercation at the local bar, resulting in injuries.",
        "label": "assault"
    },
    {
        "malayalam": "ഒരു കൂട്ടം ആളുകൾ റെയിൽവേ സ്റ്റേഷനിന് സമീപം വടികളും കല്ലുകളും ഉപയോഗിച്ച് ഇരയെ ആക്രമിച്ചു.",
        "english": "A group of people attacked the victim with sticks and stones near the railway station.",
        "label": "assault"
    },
    {
        "malayalam": "ഒരു വ്യക്തി പാർക്കിംഗ് ലോട്ടിൽ ഒരു ഗാംഗിനാൽ അടിക്കപ്പെട്ടു.",
        "english": "A person was beaten up by a gang in the parking lot.",
        "label": "assault"
    },
    
    # Traffic violations
    {
        "malayalam": "ഒരു വാഹനം പ്രധാന ക്രോസിംഗിൽ ചുവന്ന വെളിച്ചം ലംഘിച്ചു, ഇത് ഒരു അപകടത്തിന് കാരണമായി.",
        "english": "A vehicle was caught running a red light at the main intersection, causing an accident.",
        "label": "traffic_violation"
    },
    {
        "malayalam": "ഒരു വ്യക്തി മദ്യപിച്ച് വാഹനം ഓടിക്കുന്നതായി പിടിക്കപ്പെട്ടു, ബ്ലഡ് അൽക്കഹോൾ ലെവൽ 0.15 ആയിരുന്നു.",
        "english": "Driver was arrested for driving under the influence of alcohol, blood alcohol level was 0.15.",
        "label": "traffic_violation"
    },
    {
        "malayalam": "ഒരു വാഹനം 60 കിലോമീറ്റർ/മണിക്കൂർ സോൺ-ൽ 120 കിലോമീറ്റർ/മണിക്കൂർ വേഗതയിൽ ഓടിക്കുന്നതായി നിർത്തി.",
        "english": "A vehicle was stopped for speeding at 120 km/h in a 60 km/h zone.",
        "label": "traffic_violation"
    },
    
    # Domestic violence
    {
        "malayalam": "ഒരു സ്ത്രീ അവരുടെ ഭർത്താവിന്റെ ഭീഷണികൾ റിപ്പോർട്ട് ചെയ്തു, ഇതിൽ ശാരീരിക ദുരുപയോഗവും ഉൾപ്പെടുന്നു.",
        "english": "A woman reported domestic violence by her husband, including physical abuse.",
        "label": "domestic_violence"
    },
    {
        "malayalam": "ഇര റിപ്പോർട്ട് ചെയ്തത് അവരുടെ ജീവനക്കാരനാൽ ഒരു വാദത്തിനിടെ ശാരീരികമായി ആക്രമിക്കപ്പെട്ടതായാണ്.",
        "english": "The victim reported being physically assaulted by their spouse during an argument.",
        "label": "domestic_violence"
    },
    {
        "malayalam": "ഒരു സ്ത്രീ അവരുടെ ഭർത്താവിനെതിരെ വൈകാരികവും ശാരീരികവുമായ ദുരുപയോഗത്തിനായി പരാതി നൽകി.",
        "english": "A woman filed a complaint against her husband for emotional and physical abuse.",
        "label": "domestic_violence"
    },
    
    # Cybercrime
    {
        "malayalam": "ഇരയ്ക്ക് അവരുടെ ബാങ്കിൽ നിന്ന് എന്ന് പറയുന്ന വഞ്ചനാപരമായ ഇമെയിലുകൾ ലഭിച്ചു.",
        "english": "The victim received fraudulent emails claiming to be from their bank.",
        "label": "cybercrime"
    },
    {
        "malayalam": "ആരോ ഇരയുടെ സോഷ്യൽ മീഡിയ അക്കൗണ്ട് ഹാക്ക് ചെയ്ത് അനുയോജ്യമല്ലാത്ത ഉള്ളടക്കം പോസ്റ്റ് ചെയ്തു.",
        "english": "Someone hacked into the victim's social media account and posted inappropriate content.",
        "label": "cybercrime"
    },
    {
        "malayalam": "ഒരു വ്യക്തിയുടെ ബാങ്ക് അക്കൗണ്ട് ഓൺലൈൻ വഞ്ചനയിലൂടെ ചെറുക്കപ്പെട്ടു.",
        "english": "A person's bank account was compromised through online fraud.",
        "label": "cybercrime"
    },
    
    # Fraud
    {
        "malayalam": "ഒരു വ്യക്തി വ്യാജ ഓൺലൈൻ വിൽപ്പനക്കാരനാൽ വഞ്ചിക്കപ്പെട്ടു, അയാൾ പേയ്മെന്റ് എടുത്തു പക്ഷേ വാഗ്ദാനം ചെയ്ത സാധനങ്ങൾ ഒരിക്കലും എത്തിച്ചില്ല.",
        "english": "A person was cheated by a fake online seller who took payment but never delivered the promised goods.",
        "label": "fraud"
    },
    {
        "malayalam": "പരാതിക്കാരൻ ഒരു വ്യാജ ജോലി ഓഫർ കൊണ്ട് വഞ്ചിക്കപ്പെട്ടു, അതിന് മുൻകൂർ പേയ്മെന്റ് ആവശ്യമായിരുന്നു.",
        "english": "The complainant was deceived by a fake job offer that required upfront payment.",
        "label": "fraud"
    },
    {
        "malayalam": "ആരോ ഒരു ബാങ്ക് ഉദ്യോഗസ്ഥനെന്ന് നടിച്ച് സെൻസിറ്റിവ് വിവരങ്ങൾ ശേഖരിച്ചു.",
        "english": "Someone pretended to be a bank official and collected sensitive information.",
        "label": "fraud"
    },
    
    # Drug offenses
    {
        "malayalam": "പോലീസ് റൂട്ടിൻ ട്രാഫിക് പരിശോധനയിൽ ഒരു വാഹനത്തിൽ നിരോധിത മയക്കുമരുന്നുകൾ കണ്ടെത്തി.",
        "english": "Police found illegal drugs in a vehicle during a routine traffic check.",
        "label": "drug_offense"
    },
    {
        "malayalam": "ഒരു വ്യക്തി കോളേജ് കാമ്പസിന് സമീപം നിരോധിത പദാർത്ഥങ്ങൾ വിൽക്കുന്നതായി പിടിക്കപ്പെട്ടു.",
        "english": "A person was caught selling banned substances near the college campus.",
        "label": "drug_offense"
    },
    {
        "malayalam": "കൂറിയർ വഴി കൊണ്ടുപോകുന്ന ഒരു പാക്കേജിൽ മയക്കുമരുന്നുകൾ കണ്ടെത്തി.",
        "english": "Drugs were found in a package being transported through courier.",
        "label": "drug_offense"
    },
    
    # Property damage
    {
        "malayalam": "വാൻഡലുകൾ രാത്രിയിൽ ഒരു ലോക്കൽ ഷോപ്പിന്റെ ജനാലകൾ തകർത്ത് ബാഹ്യഭാഗം കേടാക്കി.",
        "english": "Vandals broke the windows and damaged the exterior of a local shop during the night.",
        "label": "property_damage"
    },
    {
        "malayalam": "ആരോ പബ്ലിക് ലൈബ്രറി കെട്ടിടത്തിന്റെ മതിലുകളിൽ ഗ്രാഫിറ്റി സ്പ്രേ പെയിന്റ് ചെയ്തു.",
        "english": "Someone spray-painted graffiti on the walls of the public library building.",
        "label": "property_damage"
    },
    {
        "malayalam": "പാർക്കിംഗ് ലോട്ടിൽ ഒരു കാറിനെ വാൻഡലൈസ് ചെയ്തു, അതിൽ മാറ്റങ്ങളും ഡെന്റുകളും ഉണ്ടായി.",
        "english": "A car was vandalized in the parking lot with scratches and dents.",
        "label": "property_damage"
    },
    
    # Harassment
    {
        "malayalam": "ഒരു വ്യക്തി അജ്ഞാതനായ ഒരു നമ്പറിൽ നിന്ന് ഭീഷണികരമായ ഫോൺ കോളുകൾ ലഭിക്കുന്നതായി റിപ്പോർട്ട് ചെയ്തു.",
        "english": "A person reported receiving threatening phone calls from an unknown number.",
        "label": "harassment"
    },
    {
        "malayalam": "ഇര അവരുടെ മുൻ പങ്കാളിയാൽ സോഷ്യൽ മീഡിയയിലൂടെ സ്റ്റോക്ക് ചെയ്യപ്പെട്ട് ശല്യപ്പെടുത്തപ്പെട്ടു.",
        "english": "The victim was stalked and harassed by their ex-partner through social media.",
        "label": "harassment"
    },
    {
        "malayalam": "ഒരു സ്ത്രീ ജോലിസ്ഥലത്ത് അവരുടെ സഹപ്രവർത്തകനാൽ ശല്യപ്പെടുത്തപ്പെടുന്നതായി റിപ്പോർട്ട് ചെയ്തു.",
        "english": "A woman reported being harassed by her colleague at the workplace.",
        "label": "harassment"
    },
    
    # Other
    {
        "malayalam": "ഒരു വ്യക്തി അവരുടെ വീടിന് പുറത്ത് സംശയാസ്പദമായ ഒരു പാക്കേജ് കണ്ടെന്ന് റിപ്പോർട്ട് ചെയ്തു, അതിന് റിട്ടേൺ വിലാസമില്ല.",
        "english": "A person reported finding a suspicious package left outside their house with no return address.",
        "label": "other"
    },
    {
        "malayalam": "പരാതിക്കാരൻ അടുത്തുള്ള നിർമ്മാണ സ്ഥലത്ത് നിന്നുള്ള ശബ്ദ മലിനീകരണത്തെക്കുറിച്ച് റിപ്പോർട്ട് ചെയ്തു.",
        "english": "The complainant reported noise pollution from a nearby construction site.",
        "label": "other"
    },
    {
        "malayalam": "ഒരു വ്യക്തി അവരുടെ അയൽപക്കത്ത് സംശയാസ്പദമായ പ്രവർത്തനങ്ങൾ കണ്ടെന്ന് റിപ്പോർട്ട് ചെയ്തു.",
        "english": "A person reported seeing suspicious activity in their neighborhood.",
        "label": "other"
    }
]

def create_malayalam_dataset():
    """Create Malayalam FIR dataset"""
    # Create DataFrame
    df = pd.DataFrame(MALAYALAM_FIR_DATA)
    
    # Save Malayalam version
    malayalam_df = df[['malayalam', 'label']].copy()
    malayalam_df.columns = ['text', 'label']
    malayalam_df.to_csv("malayalam_fir_dataset.csv", index=False)
    
    # Save English version
    english_df = df[['english', 'label']].copy()
    english_df.columns = ['text', 'label']
    english_df.to_csv("english_fir_dataset.csv", index=False)
    
    # Save combined version
    combined_data = []
    for _, row in df.iterrows():
        # Add Malayalam entry
        combined_data.append({
            'text': row['malayalam'],
            'label': row['label'],
            'language': 'malayalam'
        })
        # Add English entry
        combined_data.append({
            'text': row['english'],
            'label': row['label'],
            'language': 'english'
        })
    
    combined_df = pd.DataFrame(combined_data)
    combined_df.to_csv("combined_fir_dataset.csv", index=False)
    
    print(f"Created Malayalam FIR dataset with {len(MALAYALAM_FIR_DATA)} samples")
    print("Files created:")
    print("  - malayalam_fir_dataset.csv (Malayalam only)")
    print("  - english_fir_dataset.csv (English only)")
    print("  - combined_fir_dataset.csv (Both languages)")
    
    print("\nClass distribution:")
    label_counts = df['label'].value_counts()
    for label, count in label_counts.items():
        print(f"  {label}: {count} samples")
    
    print("\nSample Malayalam entries:")
    for i, row in df.head(3).iterrows():
        print(f"  {i+1}. {row['malayalam'][:50]}... -> {row['label']}")

if __name__ == "__main__":
    create_malayalam_dataset() 