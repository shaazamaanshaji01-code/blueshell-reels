# food: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd355', 'seafood_lover', 'B', 'beach', 'കടൽ വിഭവങ്ങൾ ഇഷ്ടപ്പെടുന്നവർക്ക്', [('A', 'wide', 'നിഖിലേ, ഹൗസ്ബോട്ടിൽ കൊഞ്ചും ഞണ്ടും ഒക്കെ കിട്ടുമോ? എനിക്ക് സീഫുഡ് ഒരുപാട് ഇഷ്ടമാണ്.'), ('V', 'V', 'ദിവ്യേ, സീഫുഡ് സ്പെഷ്യൽ ആയി വേണമെങ്കിൽ നേരത്തെ ആവശ്യപ്പെടണം. ഇത് എല്ലാ മെനുവിലും ഉണ്ടാവില്ല.'), ('A', 'A', 'അപ്പോൾ മെനുവിന് പുറത്തുള്ള സാധനങ്ങൾ നമുക്ക് കിട്ടുമോ?'), ('V', 'wide', 'ചിലപ്പോൾ സാധിക്കും. പക്ഷേ ഏതൊക്കെ വിഭവങ്ങൾ കിട്ടും എന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'V', 'സീഫുഡ് ഇഷ്ടപ്പെടുന്നവർ ബുക്കിംഗ് സമയത്ത് തന്നെ അത് വാട്സാപ്പിൽ ഉറപ്പിക്കുക.'), ('A', 'wide', 'സീഫുഡ് പ്രേമിയായ എന്റെ സുഹൃത്തിന് ഇത് ഉപകാരപ്പെടും. അവനോട് ഞാൻ പറയാം.')],
 'സീഫുഡ് ഇഷ്ടമുള്ള\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['food'][0], theme='faq',
 cap_ml='സീഫുഡ് ഇഷ്ടപ്പെടുന്നവർ അലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിവരം നിങ്ങളുടെ സീഫുഡ് പ്രേമിയായ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Love seafood? Confirm your special requests like prawns or crab during houseboat booking. Send this to a seafood lover friend!',
 cap_mg='Seafood ishtamulla friends-inu ithu ayachu kodukkuka. Houseboat booking samayathu thanne seafood items chodichu urappikkaam. Send this to your friend.')
