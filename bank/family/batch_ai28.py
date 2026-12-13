# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd131', 'elders_trip', 'B', 'jetty', 'അമ്മച്ചിക്ക് ബോട്ട് യാത്ര എളുപ്പമാണോ?', [('A', 'wide', 'അജ്മലേ, പ്രായമായവരുമായി ബോട്ട് യാത്ര പോകുമ്പോൾ ബുദ്ധിമുട്ടാകാം.'), ('V', 'V', 'ഫാത്തിമാ, ജെട്ടിയും ബോട്ടും തമ്മിലുള്ള ഗ്യാപ് ശ്രദ്ധിക്കാറുണ്ടോ?'), ('A', 'A', 'കയറാൻ സ്റ്റെപ്പുകൾ ഉണ്ടോ എന്ന് ചോദിച്ചു മനസ്സിലാക്കൂ.'), ('V', 'wide', 'പ്രായമായവർക്ക് ബുദ്ധിമുട്ടില്ലാതെ ബോട്ട് യാത്ര ആസ്വദിക്കാം.')],
 'പ്രായമായവരുടെ യാത്ര\nഎളുപ്പമാക്കാൻ ചോദിക്കൂ', topics.CTAS['family'][0], theme='crm',
 cap_ml='പ്രായമായവരുമായി ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ കയറുന്ന സ്ഥലം ശ്രദ്ധിക്കുക. സ്റ്റെപ്പുകളും ഗ്യാപ്പും മുൻകൂട്ടി ചോദിച്ചറിയുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Pay attention to the boarding area when traveling with elders. Ask about steps and gaps in advance. Share this information with others.',
 cap_mg='Prayamayanavarumayi boat yathra cheyymbol kayarunna sthalam shraddhikkuka. Step-ukalum gap-um munkooti chodichariyuka. Ee vivaram matrangalkku ethikku.')
