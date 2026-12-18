# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd290', 'burned_before', 'A', 'home', 'അഡ്വാൻസ് കൊടുത്താൽ എന്ത് കിട്ടണം?', [('A', 'wide', 'അരുണേ, ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ അഡ്വാൻസ് കൊടുത്താൽ മതിയോ?'), ('V', 'V', 'സ്നേഹേ, പണം നൽകിയാൽ കൃത്യമായ റീസീറ്റ് വാങ്ങണം.'), ('A', 'A', 'അത് എന്തിനാണ് ഇത്ര നിർബന്ധം പറയുന്നത്?'), ('V', 'wide', 'ഇടപാടുകൾ വ്യക്തതയോടെ ഇരിക്കാൻ ഇത് ആവശ്യമാണ്.'), ('V', 'V', 'ആർക്കാണ് പണം നൽകിയത് എന്നതിന്റെ തെളിവ് കയ്യിൽ വേണം.'), ('A', 'wide', 'ഞാൻ ഇനി മുതൽ റീസീറ്റ് ചോദിച്ചു വാങ്ങാം.')],
 'അഡ്വാൻസ് തുകയ്ക്ക്\nറീസീറ്റ് ചോദിക്കുക', topics.CTAS['check'][0], theme='crm',
 cap_ml='അഡ്വാൻസ് പണം കൈമാറുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യം. സുരക്ഷിതമായി ബുക്ക് ചെയ്യാൻ ഇത് സഹായിക്കും.',
 cap_en='Always get a proper receipt when you pay an advance amount for your trip.',
 cap_mg='Advance panam kaimarumpol sraddhikkenda pradhana karyam. Surakshithamayi book cheyyan ithu sahayikkum.')
