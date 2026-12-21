# family: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd330', 'first_family_trip', 'B', 'balcony', 'ഡേ ക്രൂയിസാണോ അതോ\nരാത്രി താമസമാണോ നല്ലത്?', [('A', 'wide', 'വിവേക്, ആദ്യമായി ഫാമിലി ട്രിപ്പ് പോകുമ്പോൾ ഡേ ക്രൂയിസ് മതിയോ അതോ രാത്രി താമസിക്കണോ?'), ('V', 'V', 'അമ്മൂ, നിങ്ങളുടെ സമയവും താല്പര്യവും അനുസരിച്ച് ഇത് തീരുമാനിക്കാം.'), ('A', 'A', 'രണ്ടും തമ്മിലുള്ള പ്രധാന വ്യത്യാസം എന്താണ്?'), ('V', 'wide', 'ക്രൂയിസിംഗ് സമയം, എസി ലഭ്യമാകുന്ന സമയം എന്നിവ ഓരോ ബോട്ടിലും മാറും.'), ('V', 'V', 'എത്ര മണിക്കൂർ യാത്ര കിട്ടുമെന്ന് വാട്സാപ്പിൽ എഴുതി ചോദിക്കണം.'), ('A', 'wide', 'എല്ലാ കാര്യങ്ങളും വ്യക്തമായി ചോദിച്ചിട്ട് തീരുമാനിക്കാം.')],
 'യാത്ര സമയം\nനേരത്തെ ചോദിക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ ഡേ ക്രൂയിസ് ആണോ സ്റ്റേ ആണോ നിങ്ങൾക്ക് വേണ്ടത്? ഓരോ ബോട്ടിനും സമയം വ്യത്യാസപ്പെടാം. സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='Deciding between a day cruise or overnight stay in Alleppey? Cruising hours vary, so confirm details before booking. Any doubts?',
 cap_mg='Alappuzha houseboatil day cruise aano stay aano nallathu? Timings oro boatilum different aayirikkum. Doubts undo?')

duo('fmd331', 'kids_small', 'B', 'houseboat', 'കുട്ടികൾക്ക് ബോട്ടിൽ\nലൈഫ് ജാക്കറ്റ് ഉണ്ടോ?', [('A', 'wide', 'ബൈജൂ, ഹൗസ്ബോട്ടിൽ കുട്ടികൾക്കായി പ്രത്യേക ലൈഫ് ജാക്കറ്റുകൾ കിട്ടുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ ബോട്ടിലും കുട്ടികളുടെ സൈസ് ജാക്കറ്റുകൾ ഉണ്ടാകില്ല.'), ('A', 'A', 'അപ്പോൾ സുരക്ഷയുടെ കാര്യം എങ്ങനെയാകും?'), ('V', 'wide', 'ബുക്കിംഗിന് മുൻപ് കുട്ടികളുടെ സൈസ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കണം.'), ('V', 'V', 'മുകളിലത്തെ ഡെക്കിലും അരികുകളിലും കുട്ടികളെ തനിയെ വിടരുത്.'), ('A', 'wide', 'ഇത് അറിഞ്ഞത് നന്നായി, കുട്ടികളുടെ സുരക്ഷ പ്രധാനമാണല്ലോ.')],
 'കുട്ടികളുടെ സുരക്ഷ\nഉറപ്പാക്കി യാത്ര ചെയ്യൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ കുട്ടികളുടെ സുരക്ഷയ്ക്കായി ചെറിയ സൈസ് ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് ചോദിക്കൂ. കൂടുതൽ അറിയാൻ ആഗ്രഹമുണ്ടോ?',
 cap_en='Ensure safety for kids on your Alleppey houseboat by asking for child-sized life jackets in advance. Want to know more tips?',
 cap_mg='Alappuzha houseboatil kuttikalkkayulla life jacket undennu urappakkuka. Safety-il compromise cheyyalle. Kooduthal ariyanamo?')

duo('fmt332', 'joint_family', 'A', 'home', '3 കാര്യം:\nവലിയ ഫാമിലി ട്രിപ്പിന്!', [('A', 'wide', 'അരുണേ, ഒരു വലിയ ഫാമിലി ട്രിപ്പ് പ്ലാൻ ചെയ്യുമ്പോൾ എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'സ്നേഹേ, ആദ്യം ബെഡ്റൂമുകളുടെ എണ്ണവും അതിഥികളുടെ പരിധിയും ചോദിക്കണം.'), ('A', 'A', 'രണ്ടാമത്തെ കാര്യം എന്താണ്?'), ('V', 'wide', 'എല്ലാവർക്കും ഇരിക്കാൻ സൗകര്യമുണ്ടോ എന്നും എസി സമയം എപ്പോഴാണെന്നും ചോദിക്കുക.'), ('V', 'V', 'മൂന്നാമതായി, പോകുന്ന റൂട്ട് ഏതൊക്കെയാണെന്ന് നേരത്തെ വാട്സാപ്പിൽ വാങ്ങുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ അറിഞ്ഞാൽ യാത്ര സമാധാനമായി നടക്കും.')],
 'ഗ്രൂപ്പ് ട്രിപ്പിന്\nഇതൊക്കെ ചോദിക്കൂ', topics.CTAS['family'][0], theme='tip',
 cap_ml='വലിയ കുടുംബവുമായി ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുകയാണോ? ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ. നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Planning an Alleppey houseboat trip with a large family? Check these 3 things before booking. Let us know your thoughts.',
 cap_mg='Valiya family trip Alappuzha houseboatil plan cheyyunno? Ee 3 karyangal marakkalle. Ningalude abhiprayam parayu.')

