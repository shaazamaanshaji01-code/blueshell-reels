# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd301', 'first_family_trip', 'B', 'sunset', 'ആദ്യ ഫാമിലി യാത്രയിൽ സമയം മാറുമോ?', [('A', 'wide', 'ലിജോ, ആദ്യ ഫാമിലി യാത്രയിൽ സമയം മാറുമോ?'), ('V', 'V', 'രശ്മീ, ചെക്ക്-ഇൻ, ചെക്ക്-ഔട്ട് സമയം ബോട്ട് അനുസരിച്ച് മാറും.'), ('A', 'A', 'അത് ഫിക്സഡ് അല്ലേ?'), ('V', 'wide', 'അല്ല, ഓരോ ഓപ്പറേറ്റർക്കും വ്യത്യാസപ്പെടാം.'), ('V', 'V', 'ടൈമിംഗ് മുൻകൂട്ടി ചോദിച്ച് എഴുതി വാങ്ങുക.'), ('A', 'wide', 'ഞാൻ ഇത് ഒപ്പമുള്ളവർക്ക് അയച്ചു കൊടുക്കാം.')],
 'യാത്രാ സമയം\nഎഴുതി വാങ്ങുക', topics.CTAS['family'][0], theme='new',
 cap_ml='ആദ്യമായി കുടുംബത്തോടൊപ്പം ഹൗസ്ബോട്ട് യാത്ര പോകുമ്പോൾ സമയക്രമങ്ങളെക്കുറിച്ച് അറിഞ്ഞിരിക്കുക. ഈ വീഡിയോ ആർക്കെങ്കിലും അയച്ചു കൊടുക്കൂ.',
 cap_en='Trip timings can vary for your first family trip. Send this to someone who needs it.',
 cap_mg='Aadyamayi family-yodoppam houseboat yatra poyal timing maaro? Send this to someone who needs it.')
