#!/usr/bin/env python3
"""
Create an improved dataset that better distinguishes between similar crime categories
"""

import pandas as pd

# Improved dataset with clearer distinctions between categories
improved_data = [
    # THEFT - Clear stealing scenarios
    ("A person reported that their mobile phone was stolen from their pocket while traveling in a crowded bus.", "theft"),
    ("Someone broke into the house and stole jewelry and cash while the family was away.", "theft"),
    ("A laptop was stolen from the office during lunch break.", "theft"),
    ("A bicycle was stolen from outside the shopping mall.", "theft"),
    ("A wallet was pickpocketed from a tourist at the railway station.", "theft"),
    ("A car was stolen from the parking lot during the night.", "theft"),
    ("A bag containing important documents was snatched from a pedestrian.", "theft"),
    ("A person's purse was stolen while they were shopping at the market.", "theft"),
    ("A motorcycle was stolen from outside a restaurant.", "theft"),
    ("A person's jewelry was stolen during a house burglary.", "theft"),
    
    # ASSAULT - Physical violence, not harassment
    ("Two individuals were involved in a physical altercation at the local bar, resulting in injuries.", "assault"),
    ("A group of people attacked the victim with sticks and stones near the railway station.", "assault"),
    ("A person was beaten up by a gang in the parking lot.", "assault"),
    ("There was a fight between two groups at the college campus.", "assault"),
    ("A person was assaulted with a knife during a robbery attempt.", "assault"),
    ("A man was attacked by unknown assailants in the park.", "assault"),
    ("A person was physically assaulted with a baseball bat in the alley.", "assault"),
    ("A man was punched in the face during a road rage incident.", "assault"),
    ("A person was stabbed during a street fight.", "assault"),
    ("A woman was physically attacked by a stranger in the elevator.", "assault"),
    
    # CYBERCRIME - Online/digital crimes
    ("The victim received fraudulent emails claiming to be from their bank.", "cybercrime"),
    ("Someone hacked into the victim's social media account and posted inappropriate content.", "cybercrime"),
    ("A person's bank account was compromised through online fraud.", "cybercrime"),
    ("The victim was targeted by a phishing scam asking for personal details.", "cybercrime"),
    ("Someone created a fake profile using the victim's photos and personal information.", "cybercrime"),
    ("A person's computer was infected with ransomware demanding payment.", "cybercrime"),
    ("Someone used the victim's credit card information for online purchases.", "cybercrime"),
    ("A person's email account was hacked and used to send spam.", "cybercrime"),
    ("Someone accessed the victim's online banking without authorization.", "cybercrime"),
    ("A person was blackmailed with private photos obtained through hacking.", "cybercrime"),
    
    # FRAUD - Financial deception
    ("A person was cheated by a fake online seller who took payment but never delivered goods.", "fraud"),
    ("The complainant was deceived by a fake job offer that required upfront payment.", "fraud"),
    ("Someone pretended to be a bank official and collected sensitive information.", "fraud"),
    ("A fake investment scheme promised high returns but turned out to be a scam.", "fraud"),
    ("A person was tricked into paying for fake lottery winnings.", "fraud"),
    ("Someone posed as a government official and demanded money for fake services.", "fraud"),
    ("A person was scammed by a fake charity asking for donations.", "fraud"),
    ("Someone sold counterfeit products claiming they were genuine.", "fraud"),
    ("A person was tricked into giving money for fake medical treatment.", "fraud"),
    ("Someone used fake documents to obtain a loan.", "fraud"),
    
    # DRUG_OFFENSE - Drug-related crimes
    ("Police found illegal drugs in a vehicle during a routine traffic check.", "drug_offense"),
    ("A person was caught selling banned substances near the college campus.", "drug_offense"),
    ("Drugs were found in a package being transported through courier.", "drug_offense"),
    ("A person was arrested for possession of narcotics.", "drug_offense"),
    ("Police raided a house and found drug manufacturing equipment.", "drug_offense"),
    ("A person was caught with marijuana in their possession.", "drug_offense"),
    ("Someone was arrested for selling prescription drugs illegally.", "drug_offense"),
    ("Police found a drug trafficking operation in an apartment.", "drug_offense"),
    ("A person was caught with cocaine at the airport.", "drug_offense"),
    ("Someone was arrested for growing illegal substances in their backyard.", "drug_offense"),
    
    # TRAFFIC_VIOLATION - Traffic-related offenses
    ("A vehicle was caught running a red light at the main intersection.", "traffic_violation"),
    ("The driver was found to be driving under the influence of alcohol.", "traffic_violation"),
    ("A vehicle was stopped for speeding at 120 km/h in a 60 km/h zone.", "traffic_violation"),
    ("Driver was arrested for driving under the influence of alcohol, blood alcohol level was 0.15.", "traffic_violation"),
    ("A person was caught drinking and driving on the highway, failing the breathalyzer test.", "traffic_violation"),
    ("A driver was caught using a mobile phone while driving.", "traffic_violation"),
    ("A vehicle was stopped for not wearing seatbelts.", "traffic_violation"),
    ("A driver was caught driving without a valid license.", "traffic_violation"),
    ("A vehicle was stopped for illegal parking in a no-parking zone.", "traffic_violation"),
    ("A driver was caught driving without proper vehicle registration.", "traffic_violation"),
    
    # DOMESTIC_VIOLENCE - Family/spouse violence (not harassment)
    ("A woman reported domestic violence by her husband, including physical abuse.", "domestic_violence"),
    ("The victim reported being physically assaulted by their spouse during an argument.", "domestic_violence"),
    ("A woman filed a complaint against her husband for emotional and physical abuse.", "domestic_violence"),
    ("Children were found to be victims of domestic violence in their home.", "domestic_violence"),
    ("A man was arrested for assaulting his wife during a domestic dispute.", "domestic_violence"),
    ("A woman was threatened by her partner with a weapon in their home.", "domestic_violence"),
    ("A person was emotionally abused by their family member at home.", "domestic_violence"),
    ("A child was physically abused by their parent in the family home.", "domestic_violence"),
    ("A woman was financially controlled by her abusive partner in their relationship.", "domestic_violence"),
    ("A person was isolated from friends and family by their abusive spouse.", "domestic_violence"),
    
    # PROPERTY_DAMAGE - Damage to property (not assault)
    ("Vandals broke the windows and damaged the exterior of a local shop.", "property_damage"),
    ("Someone spray-painted graffiti on the walls of the public library building.", "property_damage"),
    ("A car was vandalized in the parking lot with scratches and dents.", "property_damage"),
    ("Public property was damaged during a protest march.", "property_damage"),
    ("Someone intentionally damaged the ATM machine to steal money.", "property_damage"),
    ("A person's house was vandalized with broken windows and spray paint.", "property_damage"),
    ("Someone damaged the school building by throwing rocks.", "property_damage"),
    ("A person's car was keyed in the parking lot.", "property_damage"),
    ("Someone broke into a building and caused extensive damage.", "property_damage"),
    ("A person's fence was destroyed by vandals.", "property_damage"),
    
    # HARASSMENT - Non-physical intimidation/stalking (not assault or domestic violence)
    ("A person reported receiving threatening phone calls from an unknown number.", "harassment"),
    ("The victim was stalked and harassed by their ex-partner through social media.", "harassment"),
    ("A woman reported being harassed by her colleague at the workplace.", "harassment"),
    ("Someone was sending inappropriate messages to a minor online.", "harassment"),
    ("A person was being followed and threatened by an unknown individual.", "harassment"),
    ("A person received unwanted sexual advances at work.", "harassment"),
    ("Someone was cyberbullying a student online.", "harassment"),
    ("A person was being harassed by their neighbor with loud music.", "harassment"),
    ("Someone was sending threatening letters to a person's home.", "harassment"),
    ("A person was being harassed by multiple people at school.", "harassment"),
    
    # OTHER - Non-criminal complaints (not theft or harassment)
    ("A person reported finding a suspicious package left outside their house.", "other"),
    ("The complainant reported noise pollution from a nearby construction site.", "other"),
    ("A person reported seeing suspicious activity in their neighborhood.", "other"),
    ("Someone reported a missing person case to the police.", "other"),
    ("A person reported unauthorized access to their property.", "other"),
    ("A person reported a stray animal causing problems in the area.", "other"),
    ("Someone reported a tree that fell and blocked the road.", "other"),
    ("A person reported a suspicious person loitering in the area.", "other"),
    ("Someone reported a fire hazard in an abandoned building.", "other"),
    ("A person reported a broken streetlight that needed repair.", "other"),
]

# Create DataFrame
df = pd.DataFrame(improved_data, columns=['text', 'label'])

# Save to CSV
output_file = 'improved_fir_dataset.csv'
df.to_csv(output_file, index=False)

print(f"Improved dataset created with {len(df)} examples")
print(f"Saved to: {output_file}")

# Show class distribution
print("\nClass distribution:")
for label in df['label'].unique():
    count = len(df[df['label'] == label])
    print(f"  {label}: {count} samples")

print(f"\nTotal examples: {len(df)}")
print("\nKey improvements:")
print("- Clearer distinction between domestic_violence (family/spouse) vs harassment (non-family)")
print("- Better separation of other (non-criminal) vs theft (stealing)")
print("- More specific examples for assault (physical violence) vs harassment (intimidation)")
print("- Enhanced property_damage examples to avoid confusion with assault") 