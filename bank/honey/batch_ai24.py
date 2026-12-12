# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd123', 'budget_couple', 'B', 'jetty', 'രാത്രിയിലെ റൂം തണുപ്പ് അറിയാമോ?', [('A', 'wide', 'അജ്മലേ, എസി പ്രവർത്തിക്കുന്ന സമയം എല്ലാത്തിലും ഒന്നാണോ?'), ('V', 'V', 'ഫാത്തിമാ, ഓരോ ബോട്ട് അനുസരിച്ചും സമയം മാറും.'), ('A', 'A', 'എസി എത്ര സമയം ഉണ്ടാകുമെന്ന് ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പ് വരുത്തുക.')],
 'എസി സമയം,\nവാട്സാപ്പിൽ ചോദിക്കുക.', topics.CTAS['honey'][0], theme='new',
 cap_ml='എസി പ്രവർത്തിക്കുന്ന സമയം ഓരോ ബോട്ടിനും വ്യത്യാസമാണ്. ഇത് വാട്സാപ്പിൽ ചോദിച്ച് ഉറപ്പുവരുത്തുക. ഈ വിവരം അറിയേണ്ടവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='AC running time varies for each boat. Confirm this on WhatsApp. Send this to those who need to know this info.',
 cap_mg='AC pravarthikkunna samayam oru boatinum vyathyasamanu. Ithu WhatsAppil chodichu urappuvaruthuka. Ee vivaram ariyendavarkku ithu ayachu kodukkoo.')

duo('hnd126', 'surprise_planner', 'B', 'veranda', 'ബോട്ടിലെ ചെക്ക്-ഔട്ട് സമയം അറിയാമോ?', [('A', 'wide', 'ബാലാ, രാവിലെ എത്ര മണിക്കാണ് ബോട്ട് യാത്ര അവസാനിപ്പിക്കുന്നത്?'), ('V', 'V', 'ശാന്തേ, സമയം ഓരോ ബോട്ട് അനുസരിച്ച് മാറും.'), ('A', 'A', 'ചെക്ക്-ഔട്ട് സമയം കൃത്യമായി ചോദിച്ചറിയുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ച് എഴുതി വാങ്ങുക.')],
 'ചെക്ക്-ഔട്ട് സമയം,\nവാട്സാപ്പിൽ ചോദിക്കുക.', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ചെക്ക്-ഔട്ട് സമയം ഓരോ ബോട്ടിനും വ്യത്യാസപ്പെട്ടിരിക്കുന്നു. ഇത് വാട്സാപ്പിൽ ചോദിച്ചു മനസ്സിലാക്കുക. ഈ അറിവ് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check-out time varies for each boat. Understand this by asking on WhatsApp. Send this knowledge to your friends.',
 cap_mg='Check-out samayam oru boatinum vyathyasappettirikkunnu. Ithu WhatsAppil chodichu manassilakkuka. Ee arivu suhruthukkalukku ayachu kodukkoo.')

