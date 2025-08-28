import spacy

# Load the spaCy language model we downloaded
nlp = spacy.load("en_core_web_sm")

# Define keywords for different intents
INTENT_KEYWORDS = {
    "open_app": ["open", "launch", "run", "start"],
    "create_file": ["create", "make", "new", "write"],
    "toggle_wifi": ["wifi", "wi-fi", "turn", "switch", "enable", "disable"],
}

# In file: smartos/core/nlu.py

# In file: smartos/core/nlu.py

def parse_command(command_text: str) -> dict:
    """
    Parses a natural language command to extract intent and entities.
    """
    doc = nlp(command_text.lower())
    intent = None
    entity = None
    action_token = None

    # --- Intent Recognition ---
    for token in doc:
        if token.lemma_ in [kw for sublist in INTENT_KEYWORDS.values() for kw in sublist]:
            action_token = token
            for intent_name, keywords in INTENT_KEYWORDS.items():
                if token.lemma_ in keywords:
                    intent = intent_name
                    break
        if intent:
            break
            
    if not intent or not action_token:
        return {"intent": "unknown", "entity": None}
    
    if intent == 'toggle_wifi':
        if 'on' in command_text.lower() or "enable" in command_text.lower():
            entity = 'on'
        elif 'off' in command_text.lower() or "disable" in command_text.lower():
            entity = 'off'

    # --- Final, Multi-Strategy Entity Recognition ---

    # Strategy 1: Bulletproof rule for filenames using string splitting
    if intent == 'create_file':
        command_lower = command_text.lower()
        if ' called ' in command_lower:
            entity = command_lower.split(' called ')[-1].strip()
            return {"intent": intent, "entity": entity}
        if ' named ' in command_lower:
            entity = command_lower.split(' named ')[-1].strip()
            return {"intent": intent, "entity": entity}

    # Strategy 2: Use dependency parsing for direct objects (good for 'open app')
    for token in doc:
        if token.head == action_token and token.dep_ == 'dobj':
            compounds = [child.text for child in token.children if child.dep_ == 'compound']
            if compounds and token.text in ['application', 'app', 'program', 'file', 'document']:
                entity = " ".join(compounds)
            else:
                entity = token.text
            break
    
    # Strategy 3 (Fallback): General scan for filename pattern
    if not entity and intent == 'create_file':
        for token in doc:
            if '.' in token.text and not token.is_punct:
                entity = token.text
                break
    
    # Strategy 4 (Final Fallback): Find the closest noun after the action
    if not entity:
        for token in doc[action_token.i + 1:]:
            if token.pos_ in ("NOUN", "PROPN"):
                entity = token.text
                break

    return {"intent": intent, "entity": entity}