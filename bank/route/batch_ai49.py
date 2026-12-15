# route: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd201', 'photo_route', 'B', 'sunset', 'സൂര്യൻ മറയുന്നത് കാണാൻ ഏത് വഴി പോകണം?', [('A', 'wide', 'ലിജോ, നല്ല വ്യൂ കിട്ടുന്ന റൂട്ട് ഏതാണെന്ന് എങ്ങനെ അറിയാം?'), ('V', 'V', 'രശ്മീ, റൂട്ടുകൾ ഫിക്സഡ് അല്ല, ദിവസവും മാറാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'അപ്പോൾ എവിടേക്കാണ് ബോട്ട് പോകുന്നതെന്ന് എങ്ങനെ അറിയും?'), ('V', 'wide', 'ഓരോ ബോട്ടിന്റെയും ക്രൂവിനോട് മുൻപ് ചോദിച്ചു മനസ്സിലാക്കണം.'), ('V', 'V', 'വെള്ളത്തിന്റെ അളവും അന്ന് നിലവിലുള്ള നിയമങ്ങളും നോക്കിയാണ് പോക്ക്.'), ('A', 'wide', 'ഞാൻ ഇത് സംബന്ധിച്ച് വാട്സാപ്പിൽ ചോദിച്ചു നോക്കാം.')],
 'സൂര്യഅസ്തമയം കാണാൻ\nറൂട്ട് ചോദിക്കൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='സൂര്യഅസ്തമയം കാണാൻ മികച്ച റൂട്ട് ഏതാണെന്ന് അറിയാമോ? റൂട്ടുകൾ ഓരോ ദിവസത്തെ സാഹചര്യങ്ങൾ അനുസരിച്ച് മാറാറുണ്ട്. ബുക്കിംഗിന് മുൻപ് ചോദിക്കുക.',
 cap_en='Looking for the best route for sunset views? Routes are not fixed and change daily. Always clarify the path before you start.',
 cap_mg='Sunset kanan ethe route edukkanam? Routes fixed alla. Munnariyppu nalki karyangal chodichu manassilakkuka.')

duo('rtd204', 'lake_vs_canal', 'A', 'houseboat', 'കായലാണോ തോടാണോ കൂടുതൽ കാണാൻ പറ്റുക?', [('A', 'wide', 'ബൈജൂ, ബോട്ട് യാത്രയിൽ കൂടുതൽ സമയം എവിടെയാണ് ഉണ്ടാകുക?'), ('V', 'V', 'ലക്ഷ്മീ, അത് തിരഞ്ഞെടുക്കുന്ന ട്രിപ്പിന്റെ ദൈർഘ്യത്തെ ആശ്രയിച്ചിരിക്കുന്നു.'), ('A', 'A', 'റൂട്ട് മാറ്റാൻ ആഗ്രഹിച്ചാൽ മാറ്റാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റില്ല, അന്ന് നിലവിലുള്ള നിയമങ്ങളും ജലനിരപ്പും നോക്കിയാണ് പോക്ക്.'), ('V', 'V', 'അതുകൊണ്ട് ഏത് വഴിയിലൂടെയാണ് പോകുന്നതെന്ന് ചോദിക്കണം.'), ('A', 'wide', 'ഞാൻ ഇത് കൃത്യമായി ചോദിച്ച് മനസ്സിലാക്കാം.')],
 'ഏത് വഴിയെന്ന്\nമുൻപ് ചോദിക്കുക', topics.CTAS['route'][0], theme='faq',
 cap_ml='കായലാണോ തോടാണോ കൂടുതൽ കാണുന്നത് എന്ന് ബോട്ടിനോട് ചോദിക്കണം. റൂട്ടുകൾ ഫിക്സഡ് അല്ലെന്ന കാര്യം ഓർക്കുക.',
 cap_en='Always ask whether the trip covers more lakes or canals. Remember that routes are never fixed.',
 cap_mg='Kayalanothodano kooduthal kanan pattachu ennu chodichu manassilakkuka. Routes fixed alla.')

