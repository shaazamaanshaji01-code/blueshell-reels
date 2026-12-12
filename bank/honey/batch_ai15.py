# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd074', 'surprise_planner', 'A', 'jetty', 'സർപ്രൈസ് പ്ലാൻ ചെയ്തോ? ഇത് അറിയുക.', [('A', 'wide', 'അജ്മലേ, കേക്ക് ഓർഡർ ചെയ്യാൻ മറന്നോ?'), ('V', 'V', 'ഫാത്തിമാ, ഓപ്പറേറ്റർ ഇത് ഒരുക്കാറുണ്ടോ?'), ('A', 'A', 'മുൻകൂട്ടി ചോദിച്ചാൽ അറിയാം.'), ('V', 'wide', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുക.')],
 'സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ\nഇത് ഓർക്കുക', topics.CTAS['honey'][0], theme='crm',
 cap_ml='യാത്രയിൽ സർപ്രൈസുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ പലർക്കും ചെറിയ അബദ്ധങ്ങൾ പറ്റാറുണ്ട്. ഇത് മുൻകൂട്ടി സംസാരിച്ച് ഉറപ്പിക്കുക. ഇത്തരം കാര്യങ്ങൾ അറിയേണ്ട സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='Planning surprises requires advance confirmation. Always get the details in writing. Send this to someone who needs to know.',
 cap_mg='Surprise plan cheyyumbol aalu shradhikkendathu enthaanu? Ithupole munpu chodikku. Friendsinu share cheyyu.')

duo('hnd075', 'budget_couple', 'A', 'canal', 'ബോട്ടിലെ റൂമുകൾ എങ്ങനെ അറിയാം?', [('A', 'wide', 'സുനിലേ, എല്ലാ റൂമുകളും ഒരേപോലെയാണോ?'), ('V', 'V', 'പ്രിയേ, വ്യത്യസ്തമായ സൗകര്യങ്ങൾ ആകാം.'), ('A', 'A', 'ചിത്രങ്ങൾ വാട്സാപ്പിൽ ചോദിക്കുക.'), ('V', 'wide', 'വ്യക്തത വരുത്തി മാത്രം മുന്നോട്ട് പോവുക.')],
 'റൂമുകളുടെ വിവരങ്ങൾ\nമുൻകൂട്ടി ചോദിക്കുക', topics.CTAS['honey'][0], theme='new',
 cap_ml='ബോട്ടിന്റെ റൂമുകളെക്കുറിച്ചുള്ള വിവരങ്ങൾ പലപ്പോഴും ആളുകൾ ശ്രദ്ധിക്കാറില്ല. യാത്രയ്ക്ക് മുൻപ് കൃത്യമായ വിവരങ്ങൾ ചോദിച്ചറിയുക. ഇത് അറിയേണ്ട കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Room details in boats can vary significantly. Always ask for pictures and details beforehand. Send this to a friend who needs it.',
 cap_mg='Room detailsariyathirikkaruthu. Munpu chodiyl manasilakkuka. Ithu ariyenda frindsinu share cheyyu.')

duo('hnd079', 'surprise_planner', 'B', 'ferry', 'സ്പെഷ്യൽ അലങ്കാരം ബോട്ടിൽ കിട്ടുമോ?', [('A', 'wide', 'ടോണീ, പൂക്കൾ കൊണ്ടുള്ള അലങ്കാരം വേണം.'), ('V', 'V', 'മീരേ, ഇത് എല്ലാ ബോട്ടിലും ഉണ്ടാവില്ല.'), ('A', 'A', 'ഓപ്പറേറ്ററോട് നേരിട്ട് ചോദിക്കുക.'), ('V', 'wide', 'മറുപടി വാട്സാപ്പിൽ വാങ്ങി സൂക്ഷിക്കുക.')],
 'പ്രത്യേക ആവശ്യങ്ങൾക്കായി\nഇത് മുൻകൂട്ടി ചോദിക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='ബോട്ടിൽ പ്രത്യേക അലങ്കാരങ്ങൾ ആഗ്രഹിക്കുന്നുവെങ്കിൽ മുൻകൂട്ടി സംസാരിക്കുക. എല്ലാ ബോട്ടുകളിലും ഇത് ലഭ്യമല്ല. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Special decorations depend on the operator. Always confirm in advance. Share this with friends planning a trip.',
 cap_mg='Special decoration venamenkil munpu chodikku. Whatsappil confirm cheyyu. Share cheyyu.')

