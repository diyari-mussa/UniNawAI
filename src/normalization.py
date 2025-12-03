import re

# ==========================================
# PHASE 1: Data Cleaning & Validation
# ==========================================
# This module handles the normalization of text and the initial filtering of non-name entries.
# It serves as the first gatekeeper in the pipeline to ensure data quality before clustering.

def normalize_text(text: str) -> str:
    """
    Normalize Kurdish, Arabic, and English text for consistent processing.
    """
    if not isinstance(text, str):
        return ""
    
    text = text.lower().strip()
    
    # Arabic/Kurdish Normalization mappings
    replacements = {
        'ك': 'ک',  # Arabic Kaf to Kurdish/Persian Kaf
        'ي': 'ی',  # Arabic Ya to Kurdish/Persian Ye
        'ى': 'ی',  # Alif Maqsura to Ye
        'ة': 'ه',  # Ta Marbuta to He (often interchangeable in informal writing)
        'هـ': 'ه', # He with Tatweel
        'إ': 'ا',  # Alif variations
        'أ': 'ا',
        'آ': 'ا',
        'ؤ': 'و',  # Waw variations (context dependent, but good for fuzzy matching)
        'ڤ': 'v',  # Kurdish V
        'چ': 'ch', # Che
        'پ': 'p',  # Pe
        'ژ': 'zh', # Zhe
        'گ': 'g',  # Gaf
    }
    
    # Note: We are NOT replacing characters that change the meaning significantly yet,
    # but standardizing the script.
    
    for char, replacement in replacements.items():
        # We only replace Arabic/Persian specific chars to their standard Kurdish/Persian form
        # We don't transliterate to English here yet.
        if replacement in ['v', 'ch', 'p', 'zh', 'g']:
             continue # Skip transliteration for now, keep script consistent
        text = text.replace(char, replacement)

    # specific fix for the replacements loop above which was mixed. 
    # Let's do a cleaner pass for script unification.
    
    script_map = {
        'ك': 'ک',
        'ي': 'ی',
        'ى': 'ی',
        'ة': 'ه',
        'هـ': 'ه',
        'إ': 'ا',
        'أ': 'ا',
        'آ': 'ا',
    }
    
    for char, replacement in script_map.items():
        text = text.replace(char, replacement)
        
    # Remove non-alphanumeric characters (keep basic punctuation if needed)
    # This regex keeps Arabic/Persian/Kurdish chars and English letters
    # \u0600-\u06FF covers Arabic script
    # \u0750-\u077F covers Arabic Supplement (includes Kurdish chars like پ چ ژ گ ڤ)
    text = re.sub(r'[^\w\s\u0600-\u06FF\u0750-\u077F]', '', text)
    
    return text

def is_likely_name(text: str) -> bool:
    """
    Simple heuristic to check if a string is likely a name.
    In the real app, this would be replaced/augmented by the AI classifier.
    """
    if not text:
        return False
    
    # Reject if it contains digits
    if any(char.isdigit() for char in text):
        return False
        
    # Reject if it has too many words (e.g. a sentence)
    if len(text.split()) > 4:
        return False
        
    return True
