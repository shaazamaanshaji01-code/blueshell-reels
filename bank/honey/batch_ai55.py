# honey: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd254', 'surprise_planner', 'A', 'office', 'ഹണിമൂൺ ബോട്ടിൽ ഡെക്കറേഷൻ കിട്ടുമോ?\nഇക്കാര്യം ചോദിക്കാൻ മറക്കരുത്', [('A', 'wide', 'രാഹുലേ, ഹൗസ്ബോട്ടിൽ വൈഫിന് ഒരു സർപ്രൈസ് കൊടുക്കണം, ഡെക്കറേഷൻ അവർ ചെയ്തു തരുമോ?'), ('V', 'V', 'നേഹേ, മിക്ക ബോട്ടുകളിലും ഇത് ചെയ്യാറുണ്ട്, പക്ഷെ ബുക്കിംഗിന് മുൻപേ ചോദിക്കണം.'), ('A', 'A', 'അവർ തന്നെ കേക്കും പൂക്കളും എല്ലാം റെഡിയാക്കി തരുമോ?'), ('V', 'wide', 'ഓരോ ബോട്ടുകാരും ഓരോ രീതിയിലാണ് ഇത് ചെയ്യുന്നത്, ചിലർക്ക് എക്സ്ട്രാ പേയ്മെന്റ് വേണ്ടിവരും.'), ('V', 'V', 'എന്തൊക്കെ അറേഞ്ച്മെന്റ്സ് അവർ ചെയ്യുമെന്ന് വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങണം.'), ('A', 'wide', 'ശരിയാണ്, ലാസ്റ്റ് മിനിറ്റിൽ കൺഫ്യൂഷൻ വേണ്ടല്ലോ, ഇപ്പോൾ തന്നെ ചോദിക്കാം.')],
 'സർപ്രൈസ് പ്ലാൻ ചെയ്യുമ്പോൾ\nവാട്സാപ്പിൽ കൺഫേം ചെയ്യൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിൽ സർപ്രൈസ് ഒരുക്കാൻ പ്ലാൻ ഉണ്ടോ? ഡെക്കറേഷൻ കാര്യങ്ങൾ നേരത്തെ ചോദിച്ചു ഉറപ്പിക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Planning a surprise on a houseboat? Confirm decoration details in advance via WhatsApp. Ask your doubts.',
 cap_mg='Houseboat-il surprise plan undo? Decoration karyangal nerathe chodichu urappikka. Ningalude samshayam chodikku.')

duo('hnd256', 'anniversary_couple', 'A', 'balcony', 'സൂര്യാസ്തമയ സമയത്ത് ബോട്ട് എവിടെയാകും?\nഇതൊന്ന് ചോദിച്ചു നോക്കൂ', [('A', 'wide', 'വിവേക്, വൈകുന്നേരം സൺസെറ്റ് കാണാൻ പറ്റിയ സ്ഥലത്ത് ബോട്ട് നിർത്തി തരുമോ?'), ('V', 'V', 'അമ്മൂ, സാധാരണ വൈകുന്നേരം അഞ്ചരയോടെ ബോട്ട് പാർക്ക് ചെയ്യേണ്ടി വരും.'), ('A', 'A', 'അപ്പൊ വെള്ളത്തിൽ വെച്ച് സൺസെറ്റ് കാണാൻ പറ്റില്ലേ?'), ('V', 'wide', 'പാർക്ക് ചെയ്യുന്ന സ്ഥലം അനുസരിച്ചിരിക്കും സൺസെറ്റ് കാണാൻ പറ്റുമോ എന്നത്.'), ('V', 'V', 'ഏത് ലൊക്കേഷനിലാണ് ബോട്ട് നിർത്തുന്നത് എന്ന് നേരത്തെ ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'wide', 'ഓക്കേ, നല്ല കാഴ്ച കിട്ടുന്ന സ്ഥലമാണോ എന്ന് ഞാൻ ചെക്ക് ചെയ്യാം.')],
 'പാർക്കിംഗ് ലൊക്കേഷൻ\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['honey'][0], theme='crm',
 cap_ml='ഹൗസ്ബോട്ടിലെ സൺസെറ്റ് കാഴ്ചകൾ നഷ്ടപ്പെടുത്തരുത്. പാർക്കിംഗ് ലൊക്കേഷൻ എവിടെയാണെന്ന് നേരത്തെ ചോദിക്കുക. കൂടുതൽ അറിയാൻ മെസ്സേജ് ചെയ്യൂ.',
 cap_en="Don't miss the sunset views on a houseboat. Ask about the parking location in advance. Message us to know more.",
 cap_mg='Houseboat-ile sunset kazhchakal nashtappedutharuthu. Parking location evideyanennu nerathe chodikkuka. Kooduthal ariyan message cheyyu.')
