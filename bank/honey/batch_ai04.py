# honey: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd016', 'surprise_planner', 'A', 'jetty', 'സർപ്രൈസ് കേക്ക് ബോട്ടിൽ കിട്ടുമോ?', [('A', 'wide', 'അജ്മലേ, കേക്കും അലങ്കാരവും ചെയ്യാൻ പ്ലാൻ ചെയ്തു.'), ('V', 'V', 'ഫാത്തിമാ, ഇതൊക്കെ ബോട്ട് തരുമോ?'), ('A', 'A', 'ഓപ്പറേറ്ററോട് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'ലഭ്യത ഉറപ്പാക്കി മാത്രം മുന്നോട്ട് പോവുക.')],
 'മുൻകൂട്ടി ചോദിക്കൂ\nസർപ്രൈസ് വിജയിപ്പിക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ബോട്ടിൽ കേക്കോ പ്രത്യേക അലങ്കാരങ്ങളോ കിട്ടുമോ എന്നത് ഓരോ ഓപ്പറേറ്ററെ ആശ്രയിച്ചിരിക്കുന്നു. യാത്രയ്ക്ക് മുൻപ് തന്നെ ഇത് ചോദിച്ചു മനസ്സിലാക്കുക. നിങ്ങളുടെ സുഹൃത്തുക്കളിൽ ആർക്കാണ് ഈ വിവരം ആവശ്യം?',
 cap_en='Cake and decorations on a boat depend entirely on the operator. Always ask in advance to avoid confusion. Send this to someone planning a surprise.',
 cap_mg='Boatil cake or decorations kittumo ennathu operator anusarichirikkum. Yathrakku munpu thanne ithu chodichu manassilakkuka. Ithu aarukku anupayogappedum?')

duo('hnd017', 'budget_couple', 'A', 'canal', 'സൂര്യൻ മറയുന്ന കാഴ്ച എവിടെ കാണാം?', [('A', 'wide', 'സുനിലേ, വെള്ളത്തിന് മുകളിലെ സൂര്യാസ്തമയം കാണാൻ ആഗ്രഹമുണ്ട്.'), ('V', 'V', 'പ്രിയേ, യാത്രയിൽ ഇത് കാണാൻ പറ്റുമോ?'), ('A', 'A', 'റൂട്ടും സമയവും ഓരോ ദിവസവും മാറും.'), ('V', 'wide', 'കൃത്യമായ വിവരം ചോദിച്ചു മനസ്സിലാക്കുക.')],
 'കാഴ്ചകൾ ആസ്വദിക്കാൻ\nചോദ്യം ചോദിക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='കായലിലെ സൂര്യാസ്തമയം കാണാൻ എല്ലാവർക്കും ഇഷ്ടമാണ്. എന്നാൽ റൂട്ടും സമയവും ദിവസത്തിനനുസരിച്ച് മാറാം. ഈ യാത്ര ആലോചിക്കുന്ന കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Everyone loves the sunset over the backwaters, but routes and times vary by day. Send this to a friend planning a trip.',
 cap_mg='Kayalile sunset kanan ellavarkkum ishtamanu. Pakshe routum samayavum maram. Ithu aarude kayyil ethikkum?')

duo('hnd020', 'surprise_planner', 'B', 'veranda', 'യാത്രയിൽ ശാന്തമായ നിമിഷങ്ങൾ കിട്ടുമോ?', [('A', 'wide', 'ബാലാ, തിക്കുമതിരക്കില്ലാതെ ഒരിടം വേണം.'), ('V', 'V', 'ശാന്തേ, ബോട്ട് എവിടെയൊക്കെ നിർത്തും?'), ('A', 'A', 'യാത്രാ റൂട്ട് ഓരോ ദിവസവും മാറാം.'), ('V', 'wide', 'നിർത്തുന്ന സ്ഥലങ്ങൾ ചോദിക്കുക.')],
 'ശാന്തമായ യാത്ര\nമനോഹര അനുഭവം', topics.CTAS['honey'][0], theme='new',
 cap_ml='ശാന്തമായി സമയം ചെലവഴിക്കാൻ ആഗ്രഹിക്കുന്നവർ റൂട്ടിനെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കണം. ഈ യാത്ര പ്ലാൻ ചെയ്യുന്ന ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Those looking for peaceful moments should ask about the route and quiet stops in advance. Send this to your travel partner.',
 cap_mg='Shanthamayi samayam selavazhikan agrahikkunnavar routinekkurichu munkootti chodikkuka. Ee yathra plan cheyyunna koottukaranu ithu send cheyyuka.')

