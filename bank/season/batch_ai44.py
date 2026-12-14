# season: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('snt214', 'long_weekend', 'B', 'railway', '3 കാര്യം: സീസൺ\nസമയത്ത് ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'ദിനേശേ, തിരക്കുള്ള ദിവസങ്ങളിൽ യാത്ര ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഷീബേ, ഒന്ന്, റൂട്ടും സമയവും ചോദിക്കുക. രണ്ട്, എസി സമയം ഉറപ്പാക്കുക.'), ('A', 'A', 'മൂന്നാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്.')],
 'ഈ വിവരങ്ങൾ നിങ്ങളുടെ\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['season'][0], theme='tip',
 cap_ml='സീസൺ സമയത്ത് ഹൗസ്ബോട്ട് യാത്ര ചെയ്യുന്നവർ ശ്രദ്ധിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. ഈ വിവരങ്ങൾ യാത്ര പോകുന്നവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='3 important things to note for houseboat trips during peak season. Send this to someone planning a trip.',
 cap_mg='Season samayathu houseboat yathra cheyyunnavar sradhikkenda 3 pradhana karyangal. Ee vivarangal yathra pokunnavarkku ayachu kodukku.')

