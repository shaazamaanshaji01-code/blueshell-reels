# honey: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd308', 'newly_married', 'A', 'kitchen', 'ഹണിമൂണിൽ കേക്ക് കിട്ടുമോ?', [('A', 'wide', 'രാജേഷേ, നാളെ വെഡ്ഡിംഗ്. ബോട്ടിൽ കേക്ക് കിട്ടുമോ?'), ('V', 'V', 'ബിന്ദൂ, തനിയെ കിട്ടില്ല. ഓപ്പറേറ്റർക്ക് മുൻപ് ചോദിക്കണം.'), ('A', 'A', 'എങ്ങനെ ചോദിക്കണം?'), ('V', 'wide', 'വാട്സാപ്പിൽ ചോദിച്ച് ഇത് ലിഴിലെടുക്കാൻ ശ്രമിക്കൂ.'), ('V', 'V', 'ഇല്ലെങ്കിൽ പിന്നീട് ആശയക്കുഴപ്പം വരാം.'), ('A', 'wide', 'ശരി, അപ്പോൾ ഇപ്പോൾ തന്നെ ചോദിക്കും.')],
 'ലിഴിൽ എടുക്കൂ\nസർപ്രൈസ് പ്ലാൻ ചെയ്യൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='ഹണിമൂൺ ബൗട്ട് ബുക്കിംഗ് ചെയ്യുമ്പോൾ കേക്ക് കാര്യം എങ്ങനെ ചോദിക്കണം? ഓപ്പറേറ്റർക്ക് രേഖപൂർവ്വം ചോദിക്കുന്നതാണ് നല്ലത്. നിങ്ങളുടെ സർപ്രൈസ് പ്ലാൻ വിജയകരമാകണമെങ്കിൽ ഇത് അറിയണം.',
 cap_en='How to ask for a cake on your houseboat? It is best to ask the operator in writing. Know this to make your surprise plan successful.',
 cap_mg='Houseboat booking-il cake varill ennu chodiikkanam? Operator-kku lekhin chodiikkanam. Surprise plan vijayakaramekanallu idu ariyanaanam.')

duo('hnd310', 'nri_couple', 'A', 'home', 'ബോട്ടിന്റെ ഫോട്ടോ പോലെയാണോ?', [('A', 'wide', 'അരുണേ, ഇൻസ്റ്റഗ്രാമിലെ ഫോട്ടോകൾ കണ്ട് ബുക്ക് ചെയ്തു.'), ('V', 'V', 'സ്നേഹേ, ഫോട്ടോയും യാഥാർത്ഥ്യവും വ്യത്യസ്തമാകാം.'), ('A', 'A', 'എങ്ങനെ അറിയാം?'), ('V', 'wide', 'വാട്സാപ്പിൽ റീസന്റ് വീഡിയോ അല്ലെങ്കിൽ ഫോട്ടോ വാങ്ങണം.'), ('V', 'V', 'മുറിയുടെ നില, എസി, കാഴ്ചകൾ ഇവയെല്ലാം ചോദിക്കൂ.'), ('A', 'wide', 'ബുക്കിംഗ് മുൻപ് ഇത് ചെയ്യാം.')],
 'റീസന്റ് വീഡിയോ\nവാങ്ങാൻ ചോദിക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='ഇൻസ്റ്റഗ്രാം ഫോട്ടോകൾ സത്യമാകണമെന്നില്ല. യാഥാർത്ഥ്യം അറിയണമെങ്കിൽ റീസന്റ് വീഡിയോ അല്ലെങ്കിൽ ഫോട്ടോ വാങ്ങണം. ബുക്കിംഗ് മുൻപ് ഇത് ചെയ്യുന്നത് നല്ലതാണ്.',
 cap_en='Instagram photos may not be real. To know the truth, ask for a recent video or photo. Do this before booking.',
 cap_mg='Instagram photos sathyamekanne illa. Yaathartham ariyane, recent video illa photo vaanganaam. Booking mumpul idu cheyyanum.')

duo('hnd311', 'anniversary_couple', 'B', 'sunset', 'സൂര്യൻ മറയുന്ന സമയം ഏതു?', [('A', 'wide', 'ലിജോ, അന്ന്ഡിവേഴ്സറിക്ക് സൂന്യാസതമയം കാണണം.'), ('V', 'V', 'രശ്മീ, സമയം ദിവസവും മാറിക്കൊണ്ടിരിക്കും.'), ('A', 'A', 'എപ്പോൾ ചോദിക്കണം?'), ('V', 'wide', 'യാത്രയുടെ ദിവസം അനുസരിച്ച് ഓപ്പറേറ്റർക്ക് ചോദിക്കൂ.'), ('V', 'V', 'ബോട്ട് എവിടെയായിരിക്കും എന്ന് അറിയാൻ സമയം വേണം.'), ('A', 'wide', 'ശരി, ഞാൻ അതിനനുസരിച്ച് പ്ലാൻ ചെയ്യും.')],
 'ദിവസം അനുസരിച്ച്\nസമയം ചോദിക്കൂ', topics.CTAS['honey'][0], theme='faq',
 cap_ml='സൂന്യാസതമയം കാണാൻ പറ്റിയ സമയം ദിവസവും മാറിക്കൊണ്ടിരിക്കും. യാത്രയുടെ ദിവസം അനുസരിച്ച് ഓപ്പറേറ്റർക്ക് ചോദിക്കണം. ബോട്ട് എവിടെയായിരിക്കും എന്ന് അറിയാൻ സമയം വേണം.',
 cap_en='Sunset time changes daily. Ask the operator based on your travel date. You need the time to know where the boat will be.',
 cap_mg='Sunset time divasavum mariyakondirikkum. Yaathrayude divasam anusarichu operator-kku chodiikkanam. Boat evide aayirikkum ennu ariyaanu samayam venam.')

duo('hnd312', 'surprise_planner', 'A', 'veranda', 'കേക്ക് ആരാണ് മുറിക്കുന്നത്?', [('A', 'wide', 'ബാലാ, അംബാസിഡെർക്ക് സർപ്രൈസ് കേക്ക് പ്ലാൻ ചെയ്തു.'), ('V', 'V', 'ശാന്തേ, ബോട്ടിൽ കേക്ക് കിട്ടുമോ എന്ന് ചോദിക്കണം.'), ('A', 'A', 'ഞാൻ തന്നെ കൊണ്ടുവരാം?'), ('V', 'wide', 'ഇത് ഓപ്പറേറ്ററിനെ അനുസരിച്ചാകാം, ചോദിക്കൂ.'), ('V', 'V', 'ലിഴിൽ ഇത് ചോദിച്ചാൽ പിന്നീട് പ്രശ്നമില്ല.'), ('A', 'wide', 'ശരി, ഞാൻ അത് ചെയ്യും.')],
 'ലിളിൽ ചോദിക്കൂ\nപ്രശ്നം ഒഴിവാക്കൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='സർപ്രൈസ് കേക്ക് പ്ലാൻ ചെയ്യുമ്പോൾ ബോട്ടിൽ കേക്ക് കിട്ടുമോ എന്ന് ചോദിക്കുന്നത് അത്യാവശ്യമാണ്. ഇത് ഓപ്പറേറ്ററിനെ അനുസരിച്ചാകാം. ലിഴിൽ ചോദിച്ചാൽ പിന്നീട് പ്രശ്നമില്ല.',
 cap_en='When planning a surprise cake, ask if a cake is available on the boat. It depends on the operator. Ask in writing to avoid issues.',
 cap_mg='Surprise cake plan cheyyumbol boat-il cake kittumo ennu chodiikanathu athyavasyamaanu. Idu operator-ne anusarichakam. Lile chodichal pinneda prashnamilla.')

