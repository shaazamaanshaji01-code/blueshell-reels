# honey: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd242', 'surprise_planner', 'A', 'home', 'ഹണിമൂൺ ബോട്ടിൽ കേക്ക് സർപ്രൈസ്\nനൽകാൻ പ്ലാൻ ഉണ്ടോ?', [('A', 'wide', 'അരുണേ, ഹൗസ്ബോട്ടിൽ വൈഫിന് ഒരു സർപ്രൈസ് കേക്ക് കൊടുക്കണം, അവിടെ കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, കേക്ക് അറേഞ്ച് ചെയ്യാൻ പറ്റും, പക്ഷെ അത് ബോട്ട് ഓപ്പറേറ്ററോട് നേരത്തെ പറയണം.'), ('A', 'A', 'അവർ തന്നെ അത് വാങ്ങി വെക്കുമോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിലും ഇത് വ്യത്യസ്തമായിരിക്കും, അവർ ചെയ്തു തരുമോ എന്ന് ചോദിച്ചു ഉറപ്പിക്കുക.'), ('V', 'V', 'വാട്സാപ്പിൽ മെസ്സേജ് അയച്ച് അവർ സമ്മതിച്ചാൽ മാത്രം സർപ്രൈസ് പ്ലാൻ ചെയ്യുക.'), ('A', 'wide', 'ശരി, ഇപ്പോൾ തന്നെ അവരോട് ചോദിച്ചു ഉറപ്പിക്കാം.')],
 'സർപ്രൈസ് കാര്യങ്ങൾ\nനേരത്തെ വാട്സാപ്പിൽ ചോദിക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയിൽ പ്രിയപ്പെട്ടവർക്ക് സർപ്രൈസ് നൽകാൻ ആഗ്രഹമുണ്ടോ? കേക്ക് അറേഞ്ച് ചെയ്യുന്ന കാര്യം മുൻകൂട്ടി ചോദിച്ചു ഉറപ്പാക്കുക. അയച്ചു കൊടുക്കൂ ഈ വിവരം.',
 cap_en='Planning a surprise cake on a houseboat? Always check with the operator beforehand if they can arrange it for you. Send this to someone planning a trip.',
 cap_mg='Houseboat-il surprise cake nalkano? Ithu nerathe boat operator-odu chodichu urappikkaan marakkalle. Send this to a friend.')

duo('hnd243', 'budget_couple', 'A', 'jetty', 'കുമരകം വേണോ ആലപ്പുഴ വേണോ?\nഹണിമൂൺ യാത്രയ്ക്ക് ഏതാണ് നല്ലത്?', [('A', 'wide', 'അജ്മലേ, ഹണിമൂൺ ട്രിപ്പിന് കുമരകം ആണോ അതോ ആലപ്പുഴ ആണോ കൂടുതൽ നല്ലത്?'), ('V', 'V', 'ഫാത്തിമാ, രണ്ടും നല്ലതാണ്, പക്ഷെ കാണേണ്ട കാഴ്ചകൾ അനുസരിച്ച് മാറ്റം വരും.'), ('A', 'A', 'രണ്ടിടത്തെയും കാഴ്ചകൾ തമ്മിൽ വലിയ വ്യത്യാസമുണ്ടോ?'), ('V', 'wide', 'ആലപ്പുഴയിൽ ചെറിയ തോടുകളും ഗ്രാമീണ ഭംഗിയുമാണ്, കുമരകത്ത് വലിയ കായൽ പരപ്പും.'), ('V', 'V', 'നിങ്ങൾക്ക് ഏത് തരം കാഴ്ചകളാണ് ഇഷ്ടമെന്ന് നോക്കി സ്ഥലം തിരഞ്ഞെടുക്കാം.'), ('A', 'wide', 'എങ്കിൽ ഞാൻ രണ്ട് സ്ഥലത്തെയും റൂട്ടുകൾ ഒന്ന് ചോദിച്ചു നോക്കട്ടെ.')],
 'കാഴ്ചകൾ നോക്കി\nസ്ഥലം തിരഞ്ഞെടുക്കാം', topics.CTAS['honey'][0], theme='new',
 cap_ml='ആലപ്പുഴയാണോ കുമരകമാണോ നിങ്ങളുടെ അടുത്ത യാത്രയ്ക്ക് അനുയോജ്യം? കാഴ്ചകളിലെ വ്യത്യാസം അറിഞ്ഞു വേണം ബുക്ക് ചെയ്യാൻ. നിങ്ങൾക്ക് ഏതാണ് ഇഷ്ടം?',
 cap_en='Kumarakom or Alleppey for your honeymoon? Understand the difference in views before you decide on your houseboat stay. Which one do you prefer?',
 cap_mg='Kumarakom vs Alleppey: honeymoon-nu eathu thiranjedukkanam? Kazhchakalile vyathyasam manassilakki theerumanikkaam. Comment cheyyu.')
