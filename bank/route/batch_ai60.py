# route: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd247', 'short_time', 'B', 'jetty', '5 മണിക്കൂർ ട്രിപ്പിൽ ശരിക്കും\nഎന്തൊക്കെ കാണാൻ പറ്റും?', [('A', 'wide', 'അജ്മലേ, ആലപ്പുഴയിൽ 5 മണിക്കൂർ ഡേ ക്രൂയിസ് പോയാൽ ശരിക്കും എന്തൊക്കെ കാണാൻ പറ്റും?'), ('V', 'V', 'ഫാത്തിമാ, അത് നിങ്ങൾ ഏത് ഏരിയ കവർ ചെയ്യുന്ന ബോട്ട് ആണോ ബുക്ക് ചെയ്യുന്നത് അതിനനുസരിച്ചിരിക്കും.'), ('A', 'A', 'അപ്പോൾ എല്ലാ ബോട്ടും ഒരേ സ്ഥലത്തല്ലേ പോകുന്നത്?'), ('V', 'wide', 'അല്ല, വലിയ കായലും ചെറിയ തോടുകളും ഒക്കെ ബോട്ടിന്റെ സൈസ് അനുസരിച്ചാണ് മാറുന്നത്.'), ('V', 'V', 'ചില ബോട്ടുകൾ വെമ്പനാട് കായൽ മാത്രം കാണിക്കുമ്പോൾ ചിലത് ഉൾനാടൻ തോടുകളിലൂടെ പോകും.'), ('A', 'wide', 'അപ്പോൾ ബുക്ക് ചെയ്യുമ്പോൾ തന്നെ ഏതൊക്കെ സ്ഥലത്ത് പോകുമെന്ന് ചോദിക്കണം അല്ലേ?')],
 'റൂട്ട് നേരത്തെ\nവാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='ആലപ്പുഴയിലെ 5 മണിക്കൂർ ട്രിപ്പിൽ എന്തൊക്കെ കാണാം? റൂട്ട് ഓരോ ബോട്ടിനും അനുസരിച്ച് മാറും. ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് റൂട്ട് ചോദിച്ചു മനസ്സിലാക്കൂ.',
 cap_en='What can you see in a 5-hour Alleppey cruise? Routes vary by boat and season. Ask for the route details before booking.',
 cap_mg='Alleppey-il 5 manikkoor trip-il enthokke kaanam? Route oro boat-num anusarithu maarum. Booking-nu munpu route chodikkoo.')

duo('rtd248', 'lake_vs_canal', 'A', 'canal', 'വെമ്പനാട് കായലോ അതോ\nനാട്ടിൻപുറത്തെ തോടുകളോ നല്ലത്?', [('A', 'wide', 'സുനിലേ, ഹൗസ്ബോട്ട് എടുക്കുമ്പോൾ വെമ്പനാട് കായലാണോ അതോ ചെറിയ തോടുകളാണോ കൂടുതൽ ഭംഗി?'), ('V', 'V', 'പ്രിയേ, രണ്ടിനും അതിന്റേതായ ഭംഗിയുണ്ട്, വലിയ കായലിൽ നല്ല കാറ്റും വിശാലമായ കാഴ്ചകളും കിട്ടും.'), ('A', 'A', 'ഗ്രാമങ്ങളിലെ ജീവിതം കാണണമെങ്കിൽ ഏതാണ് നല്ലത്?'), ('V', 'wide', 'അതിന് ഉൾനാടൻ തോടുകളിലൂടെ പോകുന്ന റൂട്ട് തന്നെ തിരഞ്ഞെടുക്കണം.'), ('V', 'V', 'പക്ഷേ വലിയ ഹൗസ്ബോട്ടുകൾക്ക് എല്ലാ ചെറിയ തോടുകളിലേക്കും കയറാൻ പറ്റില്ല എന്ന കാര്യം ഓർക്കണം.'), ('A', 'wide', 'അപ്പോൾ ബോട്ടിന്റെ വലിപ്പം നോക്കി റൂട്ട് പ്ലാൻ ചെയ്യണം അല്ലേ?')],
 'കാഴ്ചകൾക്ക് അനുസരിച്ച്\nബോട്ട് തിരഞ്ഞെടുക്കൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='വെമ്പനാട് കായൽ വേണോ അതോ ഉൾനാടൻ തോടുകൾ വേണോ? നിങ്ങളുടെ താല്പര്യം അനുസരിച്ച് റൂട്ട് തിരഞ്ഞെടുക്കാം. ബോട്ട് വലിപ്പവും ഇതിൽ പ്രധാനമാണ്.',
 cap_en='Vembanad lake or narrow canals? Choose your route based on the views you want. Remember, boat size affects canal access.',
 cap_mg='Vembanad lake veno atho canals veno? Ningalude thalparyam anusarichu route thirannidukkam. Boat size-um ithil pradhanam aanu.')

duo('rtd252', 'lake_vs_canal', 'B', 'ferry', 'റൂട്ട് നേരത്തെ ചോദിച്ചില്ലെങ്കിൽ\nനഷ്ടം നിങ്ങൾക്ക് തന്നെ', [('A', 'wide', 'ടോണീ, ബോട്ട് എങ്ങോട്ടാണ് പോകുന്നത് എന്ന് ഞാൻ പ്രത്യേകം ചോദിക്കണോ?'), ('V', 'V', 'മീരേ, അതെ, കാരണം വെള്ളത്തിന്റെ അളവോ മറ്റോ കാരണം അവസാന നിമിഷം റൂട്ട് മാറിയേക്കാം.'), ('A', 'A', 'റൂട്ട് മാറിയാൽ ഞാൻ എന്ത് ചെയ്യും?'), ('V', 'wide', 'അതുകൊണ്ട് തന്നെ ഏതൊക്കെ ഏരിയ കാണിക്കുമെന്ന് വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'V', 'സീസൺ അനുസരിച്ചും ബോട്ട് റേസ് ഉള്ളപ്പോഴും റൂട്ടുകളിൽ മാറ്റം വരാൻ സാധ്യതയുണ്ട്.'), ('A', 'wide', 'അപ്പോൾ എല്ലാം മുൻകൂട്ടി ചോദിക്കുന്നത് തന്നെയാണ് ബുദ്ധി.')],
 'റൂട്ട് വിവരങ്ങൾ\nവാട്സാപ്പിൽ വാങ്ങൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് റൂട്ട് എപ്പോഴും ഫിക്സ്ഡ് ആയിരിക്കില്ല. കാലാവസ്ഥയോ നിയമങ്ങളോ കാരണം മാറ്റം വരാം. എല്ലാം വാട്സാപ്പിൽ ചോദിച്ചു ഉറപ്പിക്കൂ.',
 cap_en="Houseboat routes aren't always fixed. Changes can happen due to weather or rules. Get all details confirmed on WhatsApp.",
 cap_mg='Houseboat route eppozhum fixed aayirikkilla. Weather karanam mattam varam. Ellam WhatsApp-il chodhichu urappakkuka.')

duo('rtt253', 'short_time', 'B', 'office', '3 കാര്യം: സമയം കുറവാണെങ്കിൽ\nറൂട്ട് തിരഞ്ഞെടുക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, കയ്യിൽ സമയം കുറവാണെങ്കിൽ ഏത് റൂട്ട് ആണ് തിരഞ്ഞെടുക്കേണ്ടത്?'), ('V', 'V', 'നേഹേ, ആദ്യം അറിയേണ്ടത്, സമയം കുറവാണെങ്കിൽ വലിയ കായലിലേക്ക് പോകുന്നത് ഒഴിവാക്കാം.'), ('V', 'V', 'രണ്ടാമത്, ജെട്ടിക്ക് അടുത്തുള്ള ചെറിയ തോടുകൾ വഴി പോയാൽ കൂടുതൽ കാഴ്ചകൾ കാണാം.'), ('A', 'wide', 'അപ്പോൾ മൂന്നാമത്തെ കാര്യം എന്താണ്?'), ('V', 'V', 'ബോട്ട് പുറപ്പെടുന്ന സമയം വൈകാതെ നോക്കണം, എന്നാലേ പ്ലാൻ ചെയ്ത റൂട്ട് തീർക്കാൻ പറ്റൂ.'), ('A', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ സമയം ലാഭിക്കാമല്ലോ!')],
 'കുറഞ്ഞ സമയത്തിലും\nകൂടുതൽ കാഴ്ചകൾ', topics.CTAS['route'][0], theme='tip',
 cap_ml='സമയം കുറവാണോ? ആലപ്പുഴയിൽ കുറഞ്ഞ സമയത്തിനുള്ളിൽ കൂടുതൽ കാഴ്ചകൾ കാണാൻ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. റൂട്ട് നേരത്തെ പ്ലാൻ ചെയ്യൂ.',
 cap_en='Short on time? Follow these 3 tips to see the best of Alleppey in a limited duration. Plan your route wisely.',
 cap_mg='Samayam kuravaano? Alleppey-il kuranja samayathinnullil kooduthal kazhchakal kaanan ee 3 karyangal shradhikkoo.')

