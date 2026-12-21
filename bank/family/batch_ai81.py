# family: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd337', 'elders_trip', 'A', 'jetty', 'അമ്മച്ചിക്ക് ബോട്ടിൽ കയറാൻ സഹായം വേണോ\n\nഇത് ചോദിയ്ക്കൂ', [('A', 'wide', 'അജ്മലേ, ജെറ്റിയിൽ നിന്ന് ബോട്ടിലേക്ക് അമ്മച്ചിക്ക് കയറാൻ ബുദ്ധിമുട്ട് ആകുമോ?'), ('V', 'V', 'ഫാത്തിമാ, ഗ്യാപ്പ് കടക്കാൻ സഹായം വേണോ എന്ന് ചോദിക്കണം.'), ('A', 'A', 'സാധാരണ എല്ലാവർക്കും സഹായമുണ്ടോ?'), ('V', 'wide', 'ഇല്ല, ഓരോ ബോട്ടിലും വ്യത്യാസം ഉണ്ട്. രേഖപ്പെടുത്തണം.'), ('V', 'V', 'സ്റ്റെപ്പിന്റെ ഉയരവും ഗ്യാപ്പിന്റെ വീതിയും അറിയാനും വേണം.'), ('A', 'wide', 'ഞാൻ ബുക്കിംഗ് മുന്നിൽ വാട്സ്ആപ്പിൽ ചോദിക്കാം.')],
 'ഇളയവർക്ക് സഹായം\nമുന്നായി നൽകാം', topics.CTAS['family'][0], theme='crm',
 cap_ml='അലപ്പുഴ ഹൗസ്ബോട്ടിൽ ഇളയവർക്ക് കയറാൻ എളുപ്പമാണ് എന്ന് ചോദിക്കൂ. ഗ്യാപ്പ് കടക്കാൻ സഹായം വേണോ എന്ന് രേഖപ്പെടുത്തണം. ഇളയവർക്ക് സഹായം വേണോ?',
 cap_en='Ask if help is needed to board the houseboat for elders in Alleppey. Confirm gap crossing assistance in writing. Do your elders need help?',
 cap_mg='Alappuzha houseboat boarding for elders? Confirm gap crossing help in writing. Do your elders need assistance?')

duo('fmd338', 'non_swimmers', 'A', 'beach', 'നീന്തൽ അറിയാത്തവർ ഡെക്കിൽ സുരക്ഷിതരാണോ\n\nഇത് ചോദിയ്ക്കൂ', [('A', 'wide', 'നിഖിലേ, നീന്തൽ അറിയാത്തവർ ഡെക്കിൽ നിൽക്കുമ്പോൾ സുരക്ഷിതരാണോ?'), ('V', 'V', 'ദിവ്യേ, ലൈഫ് ടോപ്പ് ധരിക്കണം എന്ന് ചോദിക്കണം.'), ('A', 'A', 'ലൈഫ് ടോപ്പ് ഇല്ലാതെ നിൽക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'ഇല്ല, ഓപ്പൺ ഡെക്കിൽ സുരക്ഷിതമല്ല. രേഖപ്പെടുത്തണം.'), ('V', 'V', 'ഓരോ ബോട്ടിലും ലൈഫ് ടോപ്പ് നയം വ്യത്യാസപ്പെടാം.'), ('A', 'wide', 'ഞാൻ ഇപ്പോൾ ലൈഫ് ടോപ്പ് നയം ചോദിക്കാം.')],
 'നീന്തൽ അറിയാത്തവർക്ക്\nലൈഫ് ടോപ്പ് വേണം', topics.CTAS['family'][0], theme='faq',
 cap_ml='അലപ്പുഴ ഹൗസ്ബോട്ടിൽ നീന്തൽ അറിയാത്തവർക്ക് ഡെക്കിൽ സുരക്ഷിതരാണോ. ലൈഫ് ടോപ്പ് ധരിക്കണം എന്ന് ചോദിക്കണം. നിങ്ങൾക്ക് നീന്തൽ അറിയാമോ?',
 cap_en='Are non-swimmers safe on the deck of an Alleppey houseboat? Ask to wear life jackets. Can you swim?',
 cap_mg='Are non-swimmers safe on Alappuzha houseboat deck? Ask to wear life jackets. Can you swim?')
