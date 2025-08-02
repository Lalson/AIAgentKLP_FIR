"""
Create a larger sample dataset for fine-tuning demonstration
"""

import pandas as pd
import random

# Sample FIR data with multiple examples per crime type
sample_data = [
    # Theft examples
    {"text": "A person reported that their mobile phone was stolen from their pocket while traveling in a crowded bus.", "label": "theft"},
    {"text": "The complainant stated that an unknown person snatched their gold chain while they were walking on the street.", "label": "theft"},
    {"text": "Someone broke into the house and stole jewelry and cash while the family was away.", "label": "theft"},
    {"text": "A laptop was stolen from the office during lunch break.", "label": "theft"},
    {"text": "A bicycle was stolen from outside the shopping mall.", "label": "theft"},
    
    # Assault examples
    {"text": "Two individuals were involved in a physical altercation at the local bar, resulting in injuries.", "label": "assault"},
    {"text": "A group of people attacked the victim with sticks and stones near the railway station.", "label": "assault"},
    {"text": "A person was beaten up by a gang in the parking lot.", "label": "assault"},
    {"text": "There was a fight between two groups at the college campus.", "label": "assault"},
    {"text": "A person was assaulted with a knife during a robbery attempt.", "label": "assault"},
    
    # Cybercrime examples
    {"text": "The victim received fraudulent emails claiming to be from their bank.", "label": "cybercrime"},
    {"text": "Someone hacked into the victim's social media account and posted inappropriate content.", "label": "cybercrime"},
    {"text": "A person's bank account was compromised through online fraud.", "label": "cybercrime"},
    {"text": "The victim was targeted by a phishing scam asking for personal details.", "label": "cybercrime"},
    {"text": "Someone created a fake profile using the victim's photos and personal information.", "label": "cybercrime"},
    
    # Fraud examples
    {"text": "A person was cheated by a fake online seller who took payment but never delivered goods.", "label": "fraud"},
    {"text": "The complainant was deceived by a fake job offer that required upfront payment.", "label": "fraud"},
    {"text": "Someone pretended to be a bank official and collected sensitive information.", "label": "fraud"},
    {"text": "A fake investment scheme promised high returns but turned out to be a scam.", "label": "fraud"},
    {"text": "A person was tricked into paying for fake lottery winnings.", "label": "fraud"},
    
    # Drug offense examples
    {"text": "Police found illegal drugs in a vehicle during a routine traffic check.", "label": "drug_offense"},
    {"text": "A person was caught selling banned substances near the college campus.", "label": "drug_offense"},
    {"text": "Drugs were found in a package being transported through courier.", "label": "drug_offense"},
    {"text": "A person was arrested for possession of narcotics.", "label": "drug_offense"},
    {"text": "Police raided a house and found drug manufacturing equipment.", "label": "drug_offense"},
    
    # Traffic violation examples
    {"text": "A vehicle was caught running a red light at the main intersection.", "label": "traffic_violation"},
    {"text": "The driver was found to be driving under the influence of alcohol.", "label": "traffic_violation"},
    {"text": "A vehicle was stopped for speeding at 120 km/h in a 60 km/h zone.", "label": "traffic_violation"},
    {"text": "Driver was arrested for driving under the influence of alcohol, blood alcohol level was 0.15.", "label": "traffic_violation"},
    {"text": "A person was caught drinking and driving on the highway, failing the breathalyzer test.", "label": "traffic_violation"},
    
    # Domestic violence examples
    {"text": "A woman reported domestic violence by her husband, including physical abuse.", "label": "domestic_violence"},
    {"text": "The victim reported being physically assaulted by their spouse during an argument.", "label": "domestic_violence"},
    {"text": "A woman filed a complaint against her husband for emotional and physical abuse.", "label": "domestic_violence"},
    {"text": "Children were found to be victims of domestic violence in their home.", "label": "domestic_violence"},
    {"text": "A man was arrested for assaulting his wife during a domestic dispute.", "label": "domestic_violence"},
    
    # Property damage examples
    {"text": "Vandals broke the windows and damaged the exterior of a local shop.", "label": "property_damage"},
    {"text": "Someone spray-painted graffiti on the walls of the public library building.", "label": "property_damage"},
    {"text": "A car was vandalized in the parking lot with scratches and dents.", "label": "property_damage"},
    {"text": "Public property was damaged during a protest march.", "label": "property_damage"},
    {"text": "Someone intentionally damaged the ATM machine to steal money.", "label": "property_damage"},
    
    # Harassment examples
    {"text": "A person reported receiving threatening phone calls from an unknown number.", "label": "harassment"},
    {"text": "The victim was stalked and harassed by their ex-partner through social media.", "label": "harassment"},
    {"text": "A woman reported being harassed by her colleague at the workplace.", "label": "harassment"},
    {"text": "Someone was sending inappropriate messages to a minor online.", "label": "harassment"},
    {"text": "A person was being followed and threatened by an unknown individual.", "label": "harassment"},
    
    # Other examples
    {"text": "A person reported finding a suspicious package left outside their house.", "label": "other"},
    {"text": "The complainant reported noise pollution from a nearby construction site.", "label": "other"},
    {"text": "A person reported seeing suspicious activity in their neighborhood.", "label": "other"},
    {"text": "Someone reported a missing person case to the police.", "label": "other"},
    {"text": "A person reported unauthorized access to their property.", "label": "other"},
]

# Create DataFrame and save to CSV
df = pd.DataFrame(sample_data)
df.to_csv("larger_sample_fir_dataset.csv", index=False)

print(f"Created larger sample dataset with {len(sample_data)} examples")
print("File saved as: larger_sample_fir_dataset.csv")
print("\nClass distribution:")
print(df['label'].value_counts()) 