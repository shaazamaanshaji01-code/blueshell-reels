# corp: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd219', 'award_trip', 'B', 'sunset', 'അവാർഡ് വിന്നേഴ്സിന് യാത്ര. ആഹാര ആവശ്യം', [('A', 'wide', 'ലിജോ, അവാർഡ് വിന്നേഴ്സിന് യാത്ര. ഫുഡ് അലർജി ഉള്ളവർ ഉണ്ട്. എന്ത് ചെയ്യും?'), ('V', 'V', 'രശ്മീ, ബുക്കിംഗ് ചെയ്യുമ്പോൾ ഫുഡ് ആവശ്യങ്ങൾ വാട്ട്സാപ്പിൽ എഴുതി അയയ്ക്കുക. അലർജി, വെജ്, നോൺ-വെജ് എല്ലാം.'), ('A', 'A', 'ശേഷമോ?'), ('V', 'wide', 'ശേഷം പറഞ്ഞാൽ ടൈം ഇല്ല. ഓപ്പറേറ്റർക്ക് മുൻപ് അറിയിച്ചാൽ മാത്രമേ സ്പെഷ്യൽ റെക്വസ്റ്റ് ചെയ്യാന് സാധിക്കൂ.'), ('V', 'V', 'എഴുത്തിൽ കിട്ടിയ മെനു കോപ്പി സേവ് ചെയ്യുക. അത് ആശ്വാസമാണ്.'), ('A', 'wide', 'ഇന്ന്തന്നെ ഫുഡ് ഡിറ്റൈൽസ് അയക്കും.')],
 'ഫുഡ് ഡിറ്റൈൽസ്\nഎഴുത്തിൽ സേവ്', topics.CTAS['corp'][0], theme='crm',
 cap_ml='അവാർഡ് ട്രിപ്പിൽ ഫുഡ് ആവശ്യങ്ങൾ മുൻപ് പറയുക. അലർജി ഉള്ളവർക്ക് സഹായിക്കും. നിങ്ങളുടെ ട്രിപ്പിൽ ഫുഡ് പ്ലാൻ ചെയ്തോ?',
 cap_en='Mention food requirements in advance for award trips. It helps those with allergies. Have you planned food for your trip?',
 cap_mg='Award trip-il food requirements munpe parayuka. Allergy ullavarku sahayikkum. Njanu trip-il food plan cheythavo?')
