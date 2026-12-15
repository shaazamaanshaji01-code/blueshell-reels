# route: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd177', 'village_life', 'A', 'homestay', 'നാട്ടിൻപുറം കാണണോ?', [('A', 'wide', 'ജോമോനേ, ഗ്രാമ ജീവിതം കാണാൻ റൂട്ട് പ്രധാനമാണോ?'), ('V', 'V', 'ടീനേ, അതെ. വെമ്പനാട് കായലിനേക്കാൾ അടുത്തുള്ള തോടുകളിലൂടെയാണ് പാടെ കാണുന്നത്.'), ('A', 'A', 'എല്ലാ ബോട്ടുകളും അവിടെ പോകുമോ?'), ('V', 'wide', 'ഇല്ല. ചിലത് വലിയ കായൽ മാത്രം. റൂട്ട് ചോദിക്കുമ്പോൾ തോട് ഉണ്ടോ എന്ന് ചോദിക്കൂ.'), ('V', 'V', 'ലിഖിതമായി ഉത്തരം വാങ്ങുന്നത് ശ്രദ്ധിക്കൂ. പിന്നെ വിശ്വാസം വരും.'), ('A', 'wide', 'നേനാ അത് ചോദിച്ച് ഉറപ്പിക്കും.')],
 'തോട് ചോദിക്കൂ.\nലിഖിതം വാങ്ങൂ.', topics.CTAS['route'][0], theme='new',
 cap_ml='നാട്ടിൻപുറം കാഴ്ചകൾ കാണാൻ റൂട്ട് പ്രധാനമാണ്. വെമ്പനാട് കായലിനേക്കാൾ അടുത്തുള്ള തോടുകളിലൂടെയാണ് ആറും കായലും കാണുന്നത്. ഹൗസ്ബോട്ട് ചോദിക്കുമ്പോൾ റൂട്ട് അന്വേഷിക്കൂ. നിങ്ങൾക്കറിയാമോ?',
 cap_en='To see village life, the route matters. You see paddy fields from the canals, not just the big lake. Ask your houseboat operator for the route details. Do you know this?',
 cap_mg='Naattinpalam kazhchakal kaananu route pradhanamaanu. Vembanad kailinukkalla duthulla thodukaliloorenda aarum kayalum kaannum. Houseboat chodikumbol route anveshikkoo. Ninge ariyamo?')

duo('rtd178', 'photo_route', 'B', 'sunset', 'ഫോട്ടോസ് എടുക്കാൻ എവിടെ?', [('A', 'wide', 'ലിജോ, നല്ല ഫോട്ടോസ് എടുക്കാൻ പറ്റിയ റൂട്ട് ഏതാണ്?'), ('V', 'V', 'രശ്മീ, സമയം അനുസരിച്ച് മാറും. ചില ചിത്രങ്ങൾക്ക് നാല് തോട് മതി.'), ('A', 'A', 'എന്നാൽ ഞാൻ എപ്പോൾ പോകണമെന്ന് അറിയില്ല നേനാ.'), ('V', 'wide', 'റൂട്ട് ചോദിക്കുമ്പോൾ സമയവും ചോദിക്കൂ. അവർ അറിയിക്കും.'), ('V', 'V', 'ഇത് ഫിക്സഡ് അല്ല. അതിനാൽ ചോദിക്കൽ പ്രധാനം.'), ('A', 'wide', 'നേനാ ചോദിച്ച് ഫോട്ടോ ടൈം അറിഞ്ഞെടുക്കാം.')],
 'സമയം ചോദിക്കൂ.\nഫോട്ടോസ് നേടൂ.', topics.CTAS['route'][0], theme='crm',
 cap_ml='ആലപ്പുഴ് ഹൗസ്ബോട്ട് ട്രിപ്പിൽ നല്ല ഫോട്ടോസ് എടുക്കാൻ റൂട്ട് മാത്രം മതിയാകില്ല. സമയവും പ്രധാനമാണ്. ഓപ്പറേറ്ററിനോട് ചോദിച്ചാൽ മാത്രം അറിയും. നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അറിയിച്ചേ പറ്റും.',
 cap_en='For good photos on your houseboat trip in Alappuzha, the route is not enough. Timing is also important. You will only know by asking the operator. Tell your friend.',
 cap_mg='Alappuzha houseboat trip-il nalla photos edukkanu route matra maziyaakilla. Samayavum pradhanam. Operatorood chodikkarum. Ninge suhruthin ithu ariyichhe pattum.')

duo('rtd179', 'short_time', 'B', 'ferry', 'ഒരു ദിവസം മാത്രം.', [('A', 'wide', 'ടോണീ, ഒരു ദിവസം മാത്രം ഉണ്ട്. എല്ലാം കാണാൻ പറ്റുമോ?'), ('V', 'V', 'മീരേ, ഇല്ല. റൂട്ട് അനുസരിച്ച് മാത്രം മതി. ചിലത് വെമ്പനാട് കായൽ മാത്രം.'), ('A', 'A', 'എങ്കിൽ ഏത് റൂട്ട് തിരഞ്ഞെടുക്കണം?'), ('V', 'wide', 'നിങ്ങൾക്ക് ഇഷ്ടം ഏതെന്ന് ചോദിക്കൂ. ചില ബോട്ടുകൾ നാല് തോട് പോകും.'), ('V', 'V', 'സമയം കുറവായതിനാൽ റൂട്ട് ലിഖിതമായി ചോദിക്കൂ.'), ('A', 'wide', 'നേനാ അത് തന്നെ ചെയ്യും. മനസ്സിലായി.')],
 'സമയം കുറവോ.\nറൂട്ട് ചോദിക്കൂ.', topics.CTAS['route'][0], theme='faq',
 cap_ml='ഒരു ദിവസം മാത്രം ഉണ്ടെങ്കിൽ എല്ലാം കാണാൻ പറ്റില്ല. ഹൗസ്ബോട്ട് റൂട്ട് അനുസരിച്ച് മാത്രം മതി. നിങ്ങൾക്ക് ഇഷ്ടം ഏതെന്ന് ചോദിക്കൂ. സുഹൃത്തിനാണോ ആലപ്പുഴ് പോകുന്നത്?',
 cap_en="If you have only one day, you can't see everything. It depends on the houseboat route. Ask which areas they cover. Is your friend going to Alappuzha?",
 cap_mg='Oru divasam matra undenkilllellam kaananu pattilla. Houseboat route anusarikkunne matra mathi. Ninge isham ethan chodikkarum. Suhruthinaano Alappuzha pokunath?')

duo('rtd180', 'village_life', 'B', 'veranda', 'കുട്ടനാട് പാടങ്ങൾ കാണണോ?', [('A', 'wide', 'ബാലാ, കുട്ടനാട്ടിലെ കടലിനേക്കാൾ താഴെയുള്ള പാടങ്ങൾ കാണാൻ പറ്റുമോ?'), ('V', 'V', 'ശാന്തേ, അതെ. പക്ഷേ റൂട്ട് അനുസരിച്ച് മാത്രം മതി. ചില ബോട്ടുകൾ അവിടെ പോകില്ല.'), ('A', 'A', 'എങ്ങനെയാണ് അറിയേണ്ടത്?'), ('V', 'wide', 'റൂട്ട് ചോദിക്കുമ്പോൾ കുട്ടനാട് ഉണ്ടോ എന്ന് ചോദിക്കൂ.'), ('V', 'V', 'ലിഖിതമായി ഉത്തരം വാങ്ങുന്നത് ശ്രദ്ധിക്കൂ. പിന്നെ വിശ്വാസം വരും.'), ('A', 'wide', 'നേനാ അത് ചോദിച്ച് ഉറപ്പിക്കും.')],
 'കുട്ടനാട് ചോദിക്കൂ.\nലിഖിതം വാങ്ങൂ.', topics.CTAS['route'][0], theme='new',
 cap_ml='കുട്ടനാട്ടിലെ കടലിനേക്കാൾ താഴെയുള്ള പാടങ്ങൾ കാണാൻ റൂട്ട് പ്രധാനമാണ്. ഓരോ ബോട്ടിനും വ്യത്യസ്തം. ഹൗസ്ബോട്ട് ചോദിക്കുമ്പോൾ കുട്ടനാട് ഉണ്ടോ എന്ന് ചോദിക്കൂ. നിങ്ങൾക്കറിയാമോ?',
 cap_en="To see Kuttanad's paddy fields below sea level, the route is key. It varies by boat. Ask your houseboat operator if Kuttanad is included. Do you know this?",
 cap_mg='Kuttanadil kadalinukkalla thaazheulla paadangal kaananu route pradhanam. Oru boat-inum vyathyastham. Houseboat chodikumbol Kuttanad undo ennodu chodikkarum. Ninge ariyamo?')
