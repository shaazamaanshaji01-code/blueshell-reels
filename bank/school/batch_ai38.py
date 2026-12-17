# school: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd166', 'pta_planner', 'A', 'veranda', 'സ്കൂൾ ട്രിപ്പ് പ്ലാൻ ചെയ്യാൻ\nഒരാൾ മാത്രം മതിയോ?', [('A', 'wide', 'ബാലാ, പിടിഎ ഗ്രൂപ്പിന്റെ യാത്രയ്ക്ക് ആരെയാണ് കോൺടാക്ട് പേഴ്സൺ ആക്കേണ്ടത്?'), ('V', 'V', 'ശാന്തേ, യാത്രയുടെ എല്ലാ കാര്യങ്ങളും സംസാരിക്കാൻ ഒരാൾ മാത്രം മുൻകൈ എടുക്കുന്നതാണ് നല്ലത്.'), ('A', 'A', 'പലരും പല കാര്യങ്ങൾ ചോദിച്ചാൽ കൺഫ്യൂഷൻ ഉണ്ടാകുമോ?'), ('V', 'wide', 'അതെ, ഭക്ഷണത്തിന്റെ കാര്യത്തിലും സമയത്തിലും മാറ്റങ്ങൾ വരാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'ഒരാൾ മാത്രം സംസാരിക്കുകയും എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങുകയും ചെയ്യുക.'), ('A', 'wide', 'അതാണ് എളുപ്പം, ആശയക്കുഴപ്പങ്ങൾ ഒഴിവാക്കാമല്ലോ.')],
 'ആശയവിനിമയം ഒരാളിലൂടെ\nമാത്രം നടത്തുക', topics.CTAS['school'][0], theme='new',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്കിംഗ് സമയത്ത് ഗ്രൂപ്പിന് വേണ്ടി ഒരാൾ മാത്രം സംസാരിക്കുന്നത് ആശയക്കുഴപ്പങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും. എല്ലാ കാര്യങ്ങളും വാട്സാപ്പിൽ ഉറപ്പാക്കുക. പ്ലാനിംഗ് തുടങ്ങിയോ?',
 cap_en='Having a single point of contact for school boat house trips helps avoid confusion. Get all details in writing via WhatsApp. Ready for the trip?',
 cap_mg='School trip plan cheyyan oru contact person mathi. Ellam WhatsApp-il ezhuthi vanganam. Ningalude planning thudangiyo?')

duo('scd168', 'ncc_nss', 'A', 'ferry', 'ഗ്രൂപ്പ് ട്രിപ്പിൽ കുട്ടികളുടെ\nഎണ്ണം മാറിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'ടോണീ, എൻസിസി ക്യാമ്പ് കഴിഞ്ഞ് വരുന്ന കുട്ടികളുടെ എണ്ണത്തിൽ മാറ്റം വന്നാൽ കുഴപ്പമുണ്ടോ?'), ('V', 'V', 'മീരേ, ഉണ്ട്, ബോട്ടിന്റെ കപ്പാസിറ്റി അനുസരിച്ചേ ആളുകളെ കയറ്റാൻ പാടുള്ളൂ.'), ('A', 'A', 'അവസാന നിമിഷം അഞ്ചു പേർ കൂടിയാൽ ബോട്ട് മാറ്റേണ്ടി വരുമോ?'), ('V', 'wide', 'ഓരോ ബോട്ടിനും നിശ്ചിത എണ്ണം ആളുകളെ മാത്രമേ കയറ്റാൻ അനുവാദമുള്ളൂ.'), ('V', 'V', 'എണ്ണം കൂടുമെങ്കിൽ അത് മുൻകൂട്ടി അറിയിച്ച് വലിയ ബോട്ട് ഉറപ്പാക്കണം.'), ('A', 'wide', 'അപ്പോൾ കൃത്യമായ എണ്ണം നേരത്തെ പറയുന്നതാണ് ബുദ്ധി.')],
 'കൃത്യമായ എണ്ണം\nനേരത്തെ അറിയിക്കുക', topics.CTAS['school'][0], theme='crm',
 cap_ml='എൻസിസി അല്ലെങ്കിൽ എൻഎസ്എസ് ഗ്രൂപ്പ് യാത്രകളിൽ കുട്ടികളുടെ എണ്ണം മാറിയാൽ അത് ബോട്ടിന്റെ കപ്പാസിറ്റിയെ ബാധിക്കും. മാറ്റങ്ങൾ മുൻകൂട്ടി അറിയിക്കാൻ മറക്കരുത്. നിങ്ങളുടെ ഗ്രൂപ്പിൽ എത്ര പേരുണ്ട്?',
 cap_en='Changes in student count can affect boat capacity for NCC/NSS trips. Inform your operator early to avoid last-minute issues. How many students in your team?',
 cap_mg='Group trip varumbol student count mariyal preshnamano? Boat capacity anusariche aale kayattan pattu. Ningalude count confirm aano?')

duo('scd169', 'school_teacher', 'A', 'office', 'സ്കൂൾ ട്രിപ്പിന് ഇത് പ്ലാൻ ചെയ്യുന്ന\nഅധ്യാപകന് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'രാഹുലേ, സ്കൂൾ കുട്ടികളുടെ ടൂർ പ്ലാൻ ചെയ്യുമ്പോൾ ഏറ്റവും ആദ്യം ശ്രദ്ധിക്കേണ്ടത് എന്താണ്?'), ('V', 'V', 'നേഹേ, ബോർഡിംഗ് പോയിന്റും അവിടെ എത്തുന്ന സമയവും കൃത്യമായി പ്ലാൻ ചെയ്യണം.'), ('A', 'A', 'സമയം വൈകിയാൽ ക്രൂയിസിംഗ് സമയം കുറയുമോ?'), ('V', 'wide', 'അതെ, ഓരോ ബോട്ടിനും നിശ്ചിത സമയമുണ്ട്. വൈകി വന്നാൽ ആ സമയം നഷ്ടപ്പെടും.'), ('V', 'V', 'റൂട്ട്, ഭക്ഷണം, സമയം എന്നിവ വാട്സാപ്പിൽ മെസ്സേജ് ആയി ചോദിച്ചു വാങ്ങുക.'), ('A', 'wide', 'ഈ കാര്യങ്ങൾ പ്ലാൻ ചെയ്യുന്ന മറ്റ് ടീച്ചർമാർക്കും പറഞ്ഞു കൊടുക്കാം.')],
 'ഈ റീൽ ഒരു\nഅധ്യാപകന് അയക്കൂ', topics.CTAS['school'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്ന അധ്യാപകർക്കായി ഈ വിവരങ്ങൾ ഉപകരിക്കും. സമയം പാലിക്കുന്നതും വിവരങ്ങൾ രേഖാമൂലം വാങ്ങുന്നതും പ്രധാനമാണ്. ഈ റീൽ ഒരു അധ്യാപകന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Useful tips for teachers planning an Alleppey houseboat trip. Timings and written confirmations are crucial. Send this reel to a teacher who is planning a trip.',
 cap_mg='School trip plan cheyyunna teacher-markku ee reel upakarikkum. Samayam krithyamayi palikkanam. Ee reel oru teacher-ku ayachu kodukkoo.')
