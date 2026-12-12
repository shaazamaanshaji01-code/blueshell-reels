# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd084', 'budget_visitor', 'A', 'houseboat', 'ഏത് സമയമാണ് യാത്രയ്ക്ക് നല്ലത്?', [('A', 'wide', 'ബൈജൂ, രാവിലത്തെ കാഴ്ചകൾ വേറെയാണ്'), ('V', 'V', 'ലക്ഷ്മീ, വൈകുന്നേരം വേറെ അനുഭവം'), ('A', 'A', 'സമയം തിരഞ്ഞെടുക്കുന്നത് പ്രധാനമാണ്'), ('V', 'wide', 'നിങ്ങളുടെ ഇഷ്ടം പോലെ ചോദിക്കുക')],
 'ഏത് സമയം\nവേണമെന്ന് തീരുമാനിക്കുക', topics.CTAS['shikara'][0], theme='new',
 cap_ml='രാവിലെയോ വൈകുന്നേരമോ എന്നത് നിങ്ങളുടെ സൗകര്യം പോലെ തീരുമാനിക്കുക. യാത്രാ സമയം കൃത്യമായി ചോദിച്ചറിയുക. ഏത് സമയത്താണ് കായൽ യാത്ര ഇഷ്ടം?',
 cap_en='Choose morning or evening based on your preference. Always ask about the timing options. Which time do you prefer for backwater rides?',
 cap_mg='Ravaleyo vaikuneramo ennu ningalude saukaryam pole theerumanikkuka. Yathra samayam krityamayi chodichariyuka. Ethu samayathanu kayal yathra ishtam?')

duo('skt085', 'sunset_seeker', 'A', 'sunset', '3 കാര്യം: സൂര്യാസ്തമയം കാണുമ്പോൾ', [('A', 'wide', 'ലിജോ, സമയം വളരെ പ്രധാനമാണ്'), ('V', 'V', 'രശ്മീ, കൃത്യമായി ക്രമീകരിക്കണം'), ('A', 'A', 'ആദ്യം തന്നെ ചോദിച്ചറിയുക'), ('V', 'wide', 'നല്ല അനുഭവം സ്വന്തമാക്കാം')],
 'സൂര്യാസ്തമയം\nമനോഹരമായ കാഴ്ച', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='സൂര്യാസ്തമയ സമയത്ത് കായലിൽ പോകാൻ ആഗ്രഹമുണ്ടോ? സമയം എത്രയെന്ന് മുൻകൂട്ടി ചോദിക്കുക. ഈ മനോഹര കാഴ്ച കാണാൻ ആരെയാണ് ഒപ്പം കൂട്ടുന്നത്?',
 cap_en='Want to watch the sunset from the water? Ask about the exact timing in advance. Who are you taking along for this sunset trip?',
 cap_mg='Suryasthamaya samayathu kayalil pokan agrahamundo? Samayam ethrayennu munkooti chodikkuka. Ee manohara kazhcha kanan areyanu oppam kuttunnathu?')

duo('skd086', 'two_hours_only', 'A', 'canal', 'ചെറിയ ബോട്ടുകളുടെ റൂട്ട് അറിയാമോ?', [('A', 'wide', 'സുനിലേ, വലിയ ബോട്ടുകൾ പോകാത്ത വഴികൾ'), ('V', 'V', 'പ്രിയേ, ഇടത്തോടുകളിലൂടെയുള്ള യാത്ര'), ('A', 'A', 'എവിടെയെല്ലാം പോകുമെന്ന് ചോദിക്കുക'), ('V', 'wide', 'കൃത്യമായ വിവരം വാട്സാപ്പിൽ നേടുക')],
 'റൂട്ട് വിവരങ്ങൾ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='ഇടത്തോടുകളിലൂടെയുള്ള യാത്രയ്ക്ക് ചെറിയ ബോട്ടുകളാണ് നല്ലത്. ഏതെല്ലാം വഴികളിലൂടെയാണ് പോകുന്നതെന്ന് ചോദിച്ചറിയുക. തോടുകളിലൂടെയുള്ള യാത്ര നിങ്ങൾക്ക് ഇഷ്ടമാണോ?',
 cap_en='Small boats are great for narrow canals. Ask about the exact route in advance. Do you enjoy traveling through narrow canals?',
 cap_mg='Idathodukalilude yathrakku cheriya botukalanu nallathu. Evellam vazhikaliludeanu pokunnathennu chodichariyuka. Thodukalilude yathra ningalkku ishtamano?')
