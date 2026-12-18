# route: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtt256', 'photo_route', 'B', 'veranda', '3 കാര്യം: റൂട്ട് ചോദിക്കുമ്പോൾ\nഅറിയേണ്ട കാര്യങ്ങൾ', [('A', 'wide', 'ബാലാ, ഹൗസ് ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ റൂട്ടിനെ പറ്റി എന്തൊക്കെ ചോദിക്കണം?'), ('V', 'V', 'ശാന്തേ, ആദ്യം, പ്രധാന കായലാണോ അതോ ഉൾനാടൻ തോടുകളാണോ എന്ന് ചോദിക്കുക.'), ('V', 'V', 'രണ്ടാമത്, മഴയോ മറ്റോ വന്നാൽ റൂട്ടിൽ മാറ്റം വരുമോ എന്ന് ചോദിക്കണം.'), ('A', 'wide', 'മൂന്നാമത്തെ കാര്യം എന്താണ്?'), ('V', 'V', 'ഏതൊക്കെ സ്ഥലങ്ങൾ കവർ ചെയ്യുമെന്ന് വാട്സാപ്പിൽ മെസ്സേജ് ആയി ചോദിച്ചു വാങ്ങുക.'), ('A', 'wide', 'ശരിയാണ്, എല്ലാം വ്യക്തമായി നേരത്തെ അറിയുന്നത് നല്ലതാണ്.')],
 'റൂട്ട് കൃത്യമായി ചോദിച്ച്\nഎഴുതി വാങ്ങാൻ മറക്കരുത്', topics.CTAS['route'][0], theme='tip',
 cap_ml='ആലപ്പുഴ യാത്രയിൽ റൂട്ട് തിരഞ്ഞെടുക്കുമ്പോൾ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. ബുക്കിംഗ് സമയത്ത് ഈ ചോദ്യങ്ങൾ ചോദിക്കാൻ മറക്കരുത്. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്കും ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en="Note these 3 things when choosing a route in Alleppey. Don't forget to ask these questions during booking. Share this with your friends.",
 cap_mg='Alleppey yathrayil route thirannidukkumbol ee 3 karyangal sredhikkuka. Booking samayathu ee chodyangal chodikkan marakkallu.')
