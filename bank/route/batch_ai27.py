# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd114', 'lake_vs_canal', 'A', 'canal', 'വെമ്പനാട് കായൽ vs വില്ലേജ് തോടുകൾ', [('A', 'wide', 'സുനിലേ, ഏതാണ് കൂടുതൽ കാണാൻ പറ്റുക?'), ('V', 'V', 'പ്രിയേ, അത് ബോട്ടിനെയും സമയത്തെയും ആശ്രയിച്ചിരിക്കുന്നു.'), ('A', 'A', 'വലിയ കായലും തോടുകളും കവർ ചെയ്യുമോ എന്ന് ചോദിക്കണം.'), ('V', 'wide', 'കൃത്യമായ റൂട്ട് വാട്സാപ്പിൽ ഉറപ്പാക്കുക.')],
 'കായലും തോടും\nചോദിച്ചറിയുക', topics.CTAS['route'][0], theme='new',
 cap_ml='വെമ്പനാട് കായലാണോ തോടുകളാണോ കൂടുതൽ കാണാൻ കിട്ടുക എന്ന് ബോട്ട് ബുക്ക് ചെയ്യും മുൻപ് ചോദിക്കുക. റൂട്ട് വിവരങ്ങൾ വാട്സാപ്പിൽ വാങ്ങുക.',
 cap_en='Ask whether the trip covers the main lake or narrow canals before you go. Confirm the route details clearly in writing.',
 cap_mg='Vembanad kayalaano thodukalaano kooduthal ennu chodhikkuka. Route details WhatsApp-il vaanguka.')
