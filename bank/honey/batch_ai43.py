# honey: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd205', 'newly_married', 'B', 'home', 'ഹണിമൂൺ യാത്രയ്ക്ക് റെഡിയാണോ?\nഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ', [('A', 'wide', 'അരുണേ, ഹണിമൂൺ ട്രിപ്പിന് ആലപ്പുഴയിൽ ഒരു ഹൗസ്ബോട്ട് നോക്കുകയാണ്, എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം തന്നെ ഫുൾ പ്രൈവസി ഉള്ള ബോട്ട് ആണോ എന്ന് ഉറപ്പുവരുത്തണം.'), ('A', 'A', 'പിന്നെ ഭക്ഷണത്തിന്റെ കാര്യവും നേരത്തെ പറയേണ്ടി വരുമോ?'), ('V', 'wide', 'തീർച്ചയായും, മെനു എന്താണെന്നും എസി എത്ര സമയം വർക്ക് ചെയ്യുമെന്നും ചോദിക്കണം.'), ('V', 'V', 'എല്ലാം വാട്സാപ്പിൽ മെസ്സേജ് ആയി വാങ്ങി വെക്കുന്നത് പിന്നീട് തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.'), ('A', 'wide', 'ശരിയാണ്, ഈ വീഡിയോ എന്റെ പാർട്ണർക്ക് കൂടി അയച്ചു കൊടുക്കാം.')],
 'ഹണിമൂൺ യാത്ര പോകുന്ന\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ യാത്ര പ്ലാൻ ചെയ്യുന്നവർ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. നിങ്ങളുടെ ഈ യാത്ര പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Tips for planning a perfect houseboat honeymoon. Send this to someone who is planning their trip soon.',
 cap_mg='Honeymoon trip plan cheyyunnavar ithu sradhikkuka. Ee video ningalude koottukaaranu ayachu kodukkuka.')
