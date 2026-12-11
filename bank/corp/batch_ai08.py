# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd032', 'client_hosting', 'A', 'hotellobby', 'ക്ലയന്റ് യാത്രയിൽ ശ്രദ്ധിക്കേണ്ടത്?', [('A', 'wide', 'ജെയ്സൺ, സിംഗിൾ കോൺടാക്റ്റ് ആരാണ്?'), ('V', 'V', 'നീതൂ, ആരുമായി സംസാരിക്കണം?'), ('A', 'A', 'ഒരു സിംഗിൾ കോൺടാക്റ്റ് വെക്കുക.'), ('V', 'wide', 'സംശയങ്ങൾ എളുപ്പത്തിൽ തീർക്കാം.')],
 'ഒരു കോൺടാക്റ്റ്\nമാത്രം വെക്കുക', topics.CTAS['corp'][0], theme='new',
 cap_ml='ക്ലയന്റ് ഹോസ്റ്റിംഗ് യാത്രകളിൽ ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഒരേയൊരു സിംഗിൾ കോൺടാക്റ്റ് മാത്രം വെക്കുക.\nഇത് ആർക്കൊക്കെ ഷെയർ ചെയ്യണം?',
 cap_en='Keep a single contact person to avoid confusion during client hosting trips.\nWho needs to see this?',
 cap_mg='ക്ലയന്റ് ഹോസ്റ്റിംഗ് യാത്രകളിൽ ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ സിംഗിൾ കോൺടാക്റ്റ് മാത്രം ഉപയോഗിക്കുക.\nഇത് ആർക്ക് അയച്ചു കൊടുക്കും?')

duo('cpt034', 'hr_planner', 'A', 'office', '3 കാര്യം: ടീം യാത്ര സൂപ്പറാക്കാൻ', [('A', 'wide', 'രാഹുലേ, ഡേയോ ഓവർനൈറ്റോ എന്ന് തീരുമാനിക്കണം.'), ('V', 'V', 'നേഹേ, പിന്നെ എന്താണ്?'), ('A', 'A', 'ഹെഡ്കൗണ്ടും ഇൻവോയ്സ് ആവശ്യങ്ങളും.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'എല്ലാം എഴുതി\nവാങ്ങുക', topics.CTAS['corp'][0], theme='tip',
 cap_ml='ടീം യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ഡേയോ ഓവർനൈറ്റോ എന്ന് തീരുമാനിക്കുക, ഹെഡ്കൗണ്ടും ഇൻവോയ്സും എഴുതി വാങ്ങുക.\nഈ യാത്ര ആർക്ക് ഷെയർ ചെയ്യും?',
 cap_en='Decide day or overnight, clarify headcount and get invoices in writing.\nWho needs this guide?',
 cap_mg='ടീം യാത്രയ്ക്ക് ഡേയോ ഓവർനൈറ്റോ എന്ന് തീരുമാനിച്ചു ഹെഡ്കൗണ്ടും ഇൻവോയ്സും വാട്സാപ്പിൽ വാങ്ങുക.\nഇത് ആർക്ക് അയച്ചു കൊടുക്കും?')
