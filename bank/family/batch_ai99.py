# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmt410', 'elders_trip', 'B', 'homestay', '3 കാര്യം:\nപ്രായമായവരുമായി പോകുമ്പോൾ!', [('A', 'wide', 'ജോമോനേ, പ്രായമായവരുമായി ഹൗസ്ബോട്ട് പോകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'ടീനേ, ആദ്യമായി, അവർക്ക് കയറാൻ എളുപ്പമുള്ള ബോട്ട് തന്നെ നോക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'ബെഡ്റൂമിലും ടോയ്ലറ്റിലും അവർക്ക് തടസ്സമില്ലാതെ പോകാൻ പറ്റണം.'), ('V', 'V', 'മൂന്നാമത്, ഭക്ഷണത്തിൽ അവർക്ക് വേണ്ട മാറ്റങ്ങൾ നേരത്തെ പറയണം.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ നേരത്തെ വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'പ്രായമായവരുടെ സൗകര്യം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['family'][0], theme='tip',
 cap_ml='പ്രായമായവർക്കൊപ്പം ആലപ്പുഴ യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. അവരുടെ സൗകര്യങ്ങൾ നേരത്തെ ചോദിച്ചു ഉറപ്പാക്കാം. മുതിർന്നവരുമായി യാത്ര പോകുന്നവർക്ക് ഇത് ഉപകരിക്കും.',
 cap_en='3 tips for a smooth houseboat trip with elders. Focus on easy boarding, room access, and diet preferences. Ask all these details before booking your trip.',
 cap_mg='Elders-nu oppamulla yathrayil ee 3 karyangal sradhikkoo. Boarding, room access, food preferences nerathe chodikkanam. Share this with families.')

