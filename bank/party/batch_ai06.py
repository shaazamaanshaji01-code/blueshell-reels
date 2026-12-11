# party: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd029', 'birthday', 'B', 'houseboat', 'കേക്ക് വള്ളത്തിൽ എങ്ങനെ കൊണ്ടുവരും?', [('A', 'wide', 'ബൈജൂ, വള്ളത്തിൽ കേക്ക് നെട്ടോട്ടം ഓടിയില്ലേ? കേക്ക് തകർന്നാൽ പാര്ട്ടി സ്പോയിലാകും.'), ('V', 'V', 'ലക്ഷ്മീ, എന്നാൽ എങ്ങനെ സുരക്ഷിതമായി എത്തിക്കാം?'), ('A', 'A', 'ഓപ്പറേറ്ററെ ഉടനേ ചോദിക്കൂ. അവർ സഹായിക്കുമോ, നമ്മൾ കൊണ്ടുവരണോ എന്ന് വാട്സ്ആപ്പിൽ എഴുതി ചോദിക്കൂ.'), ('V', 'wide', 'ലിഖിതം കിട്ടിയാൽ മാത്രമേ സുരക്ഷിതം.')],
 'വാട്സ്ആപ്പ് ചോദ്യം\nലിഖിതം ഉറപ്പ്', topics.CTAS['party'][0], theme='faq',
 cap_ml='വള്ളത്തിൽ കേക്ക് കൊണ്ടുവരുന്നത് എങ്ങനെ? ഓപ്പറേറ്ററോട് ചോദിക്കുക. വാട്സ്ആപ്പിൽ ലിഖിതം വാങ്ങുക. നിങ്ങൾക്കിത് അറിയില്ലേ?',
 cap_en='How to bring a cake on a houseboat? Ask the operator. Get it on WhatsApp. Did you know this?',
 cap_mg='Vallathil cake konduvarathu enge? Operator-od chodiakuk. Whatsapp-il likhitham vaangunuk. Ngingkith arillay?')

duo('ptd030', 'reunion', 'A', 'jetty', 'വലിയ കൂട്ടം വള്ളത്തിൽ കയറും.', [('A', 'wide', 'അജ്മലേ, കൂട്ടുകാർ ഒത്തുകൂടാൻ വള്ളം എടുത്തു, പക്ഷേ എത്ര പേരെ കയറ്റുമെന്ന് അറിയില്ല.'), ('V', 'V', 'ഫാത്തിമാ, എന്ത് ചെയ്യാം?'), ('A', 'A', 'ഗസ്റ്റ് ലിമിറ്റ് എത്രയാണെന്ന് ഓപ്പറേറ്ററോട് ചോദിക്കുക. എഴുത്തിൽ ഉറപ്പുവരുത്തുക.'), ('V', 'wide', 'ലിമിറ്റ് അറിഞ്ഞാൽ മാത്രം കൂട്ടം ചേരൂ.')],
 'ലിമിറ്റ് ചോദിക്കൂ\nകൂട്ടം ചേരൂ', topics.CTAS['party'][0], theme='crm',
 cap_ml='വലിയ കൂട്ടം വള്ളത്തിൽ കളിക്കാൻ? ഗസ്റ്റ് ലിമിറ്റ് അറിയാം. ഓപ്പറേറ്ററോട് ചോദിക്കുക. നിങ്ങളുടെ കൂട്ടം എത്ര പേർ?',
 cap_en='Big group on a houseboat? Know the guest limit. Ask the operator. How many are in your group?',
 cap_mg='Valiya kootam vallathil keliikkan? Guest limit aariyam. Operator-od chodiakuk. Ningingude kootam ethra per?')

duo('ptd031', 'birthday', 'A', 'veranda', 'കൂട്ടുകാർക്ക് ഈ വീഡിയോ അയയ്ക്കൂ.', [('A', 'wide', 'ബാലാ, വള്ളത്തിൽ ബർത്ത്ഡേ പ്ലാൻ ചെയ്യുമ്പോൾ ഓർക്കേണ്ട ഒരു കാര്യം.'), ('V', 'V', 'ശാന്തേ, എന്ത്?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് ചോദിക്കുക: കേക്ക്, ഡികറേഷൻ, സർപ്രൈസ് ടൈമിംഗ്. എല്ലാം വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങുക.'), ('V', 'wide', 'ലിഖിതം കിട്ടിയാൽ മാത്രം ആഘോഷിക്കൂ.')],
 'സൗഹൃദത്തിന്\nഈ വീഡിയോ അയയ്ക്കൂ', topics.CTAS['party'][0], theme='new',
 cap_ml='വള്ളത്തിൽ ബർത്ത്ഡേ പ്ലാൻ ചെയ്യുന്ന സൗഹൃദങ്ങൾക്ക് ഈ വീഡിയോ അയയ്ക്കൂ. ഓപ്പറേറ്ററോട് ചോദിക്കുക. വാട്സ്ആപ്പിൽ ലിഖിതം വാങ്ങുക.',
 cap_en='Send this video to friends planning a houseboat birthday. Ask the operator. Get it on WhatsApp.',
 cap_mg='Vallathil birthday plan cheyyunna sauhrandangalku ee video ayakkum. Operator-od chodiakuk. Whatsapp-il likhitham vaangunuk.')
