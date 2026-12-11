# school: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd001', 'school_teacher', 'B', 'classroom', 'സ്കൂൾ ട്രിപ്പിന് ഒരു\nകോൺടാക്റ്റ് വേണോ?', [('A', 'wide', 'ആദർശേ, സ്കൂൾ ബോട്ട് ട്രിപ്പ് ഏകോപിപ്പിക്കാൻ എല്ലാവരും വിളിക്കേണ്ടതുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, ഇല്ല, ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഒരു അധ്യാപകനെ മെയിൻ കോൺടാക്റ്റ് ആക്കുക.'), ('A', 'A', 'അത് വഴി സമയം, ബോർഡിങ് പോയിന്റ് വിവരങ്ങൾ വ്യക്തമായി കിട്ടും.'), ('V', 'wide', 'ഒരു കോർഡിനേറ്റർ ഉണ്ടായാൽ പ്ലാനിങ് എളുപ്പമാകും.')],
 'ഒരു അധ്യാപകൻ മാത്രം\nസംസാരിക്കുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='സ്കൂൾ ബോട്ട് ട്രിപ്പുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ ആശയക്കുഴപ്പങ്ങൾ ഒഴിവാക്കാൻ ഒരു പ്രധാന അധ്യാപകനെ മാത്രം വിവരങ്ങൾക്കായി ചുമതലപ്പെടുത്തുക. ബോർഡിങ് സമയവും സ്ഥലവും വാട്സ്ആപ്പിൽ കൃത്യമായി വാങ്ങുക. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Assign one teacher as the primary point of contact for school boat trips to avoid confusion. Get all details like boarding time and location confirmed in writing. Comment below for info.',
 cap_mg='School boat trips plan cheyyumbol confusion ozhivakkan oru main teacherne matram contact aakkanam. Ellam WhatsAppil ezhuthi vanguka. Kooduthal ariyan comment cheyyu.')

duo('scd003', 'pta_planner', 'B', 'veranda', 'ഡെക്കിലെ സുരക്ഷ\nആര് നോക്കും?', [('A', 'wide', 'ബാലാ, കുട്ടികൾ ബോട്ടിന്റെ ഡെക്കിൽ കയറുമ്പോൾ ശ്രദ്ധിക്കേണ്ടതുണ്ടോ?'), ('V', 'V', 'ശാന്തേ, അതെ, ഡെക്കിൽ കുട്ടികൾ എപ്പോഴും അധ്യാപകരുടെ നിരീക്ഷണത്തിൽ ആയിരിക്കണം.'), ('A', 'A', 'സുരക്ഷ ഉറപ്പാക്കാൻ ഇത് വളരെ പ്രധാനമാണ്.'), ('V', 'wide', 'യാത്രയിൽ ഉടനീളം കൃത്യമായ ശ്രദ്ധ വേണം.')],
 'ഡെക്കിൽ കുട്ടികളെ\nഎപ്പോഴും ശ്രദ്ധിക്കുക', topics.CTAS['school'][0], theme='crm',
 cap_ml='ബോട്ടിലെ ഡെക്കിൽ കുട്ടികൾ കയറുമ്പോൾ മുതിർന്നവരുടെയോ അധ്യാപകരുടെയോ നിരീക്ഷണം നിർബന്ധമാണ്. എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റുകൾ ധരിപ്പിച്ചു എന്ന് ഉറപ്പാക്കുക. സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യുക.',
 cap_en='Students on the upper deck must be supervised by adults at all times during backwater trips. Ensure safety instructions are followed. Comment TRIP to know more.',
 cap_mg='Boattil deckil kuttikal kayarumpol teachers ennum koode undavanam. Life jackets ellavarum dharichennu urappaakkuka. Kooduthal ariyan TRIP enn comment cheyyu.')

duo('scd004', 'tuition_centre', 'A', 'office', 'പെർമിഷൻ ലെറ്റർ\nനിർബന്ധമാണോ?', [('A', 'wide', 'രാഹുലേ, ട്യൂഷൻ സെന്റർ ട്രിപ്പിന് അനുമതി പത്രം വാങ്ങേണ്ട ആവശ്യമുണ്ടോ?'), ('V', 'V', 'നേഹേ, ഉണ്ട്, സ്ഥാപനത്തിന്റെ പെർമിഷൻ ലെറ്ററുകൾ മുൻകൂട്ടി കരുതിയിരിക്കണം.'), ('A', 'A', 'റിപ്പോർട്ടിങ് സമയവും ബോർഡിങ് സ്ഥലവും ബോട്ട് ടീമുമായി നേരത്തെ എഴുതി വാങ്ങുക.'), ('V', 'wide', 'രേഖകൾ കൃത്യമാക്കിയാൽ യാത്ര സുഗമമാകും.')],
 'അനുമതി പത്രങ്ങൾ\nകരുതാൻ മറക്കരുത്', topics.CTAS['school'][0], theme='faq',
 cap_ml='ട്യൂഷൻ സ്ഥാപനങ്ങളുടെയും സ്കൂളുകളുടെയും യാത്രകൾക്ക് ആവശ്യമായ അനുമതി പത്രങ്ങൾ കയ്യിൽ കരുതുക. ക്രൂയിസിങ് സമയവും ഭക്ഷണക്രമവും വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങുക. വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Make sure to carry necessary permission letters for institutional trips. Always confirm timings and details in writing via WhatsApp. Comment for more information.',
 cap_mg='Tuition centre tripukalkku vendha permission letterukal karuthanam. Timings ellam WhatsAppil chodhichu urappaakkuka. Detailsinayi TRIP enn comment cheyyu.')

duo('scd005', 'ncc_nss', 'A', 'jetty', 'ഭക്ഷണ വിവരങ്ങൾ\nമുൻകൂട്ടി പറയണമോ?', [('A', 'wide', 'അജ്മലേ, എൻ\u200cസി\u200cസി ക്യാമ്പ് ട്രിപ്പിൽ ഭക്ഷണക്രമം നേരത്തെ അറിയിക്കണോ?'), ('V', 'V', 'ഫാത്തിമാ, അതെ, ഭക്ഷണ ആവശ്യങ്ങൾ മുൻകൂട്ടി ബോട്ട് അധികൃതരോട് ചോദിച്ച് ഉറപ്പാക്കണം.'), ('A', 'A', 'മെനുവും സമയവും വാട്സ്ആപ്പിൽ മെസ്സേജ് ആയി വാങ്ങി വെക്കുക.'), ('V', 'wide', 'മുൻകൂട്ടി അറിയുന്നത് വലിയ സഹായമാകും.')],
 'ഭക്ഷണക്രമം നേരത്തെ\nഎഴുതി വാങ്ങുക', topics.CTAS['school'][0], theme='new',
 cap_ml='വലിയ ഗ്രൂപ്പ് യാത്രകളിൽ ഭക്ഷണ ആവശ്യങ്ങളും സമയവും മുൻകൂട്ടി സംസാരിച്ച് വാട്സ്ആപ്പിൽ ഉറപ്പാക്കുക. ബോട്ട് സർവീസുകൾ അനുസരിച്ച് മാറ്റങ്ങൾ വരാം. കൂടുതൽ വിവരങ്ങൾ അറിയാൻ ട്രിപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Confirm meal preferences and timing in writing via WhatsApp before your group trip. Details vary by boat and day. Comment TRIP to get guidelines.',
 cap_mg='Group tripukalkku food time, menu ellam nerathe WhatsAppil chodichu urappaakkuka. Kooduthal ariyan TRIP enn comment cheyyൂ.')

duo('scd006', 'school_teacher', 'B', 'houseboat', 'ലൈഫ് ജാക്കറ്റ്\nഎല്ലാവർക്കും കിട്ടുമോ?', [('A', 'wide', 'ബൈജൂ, ബോട്ട് യാത്രയിൽ കുട്ടികൾക്ക് അനുയോജ്യമായ ലൈഫ് ജാക്കറ്റ് ലഭിക്കുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ലഭിക്കും, കുട്ടികളുടെ എണ്ണവും പ്രായവും മുൻകൂട്ടി അറിയിക്കണമെന്ന് മാത്രം.'), ('A', 'A', 'എല്ലാ കുട്ടികൾക്കും കൃത്യമായ സൈസിലുള്ള ജാക്കറ്റുകൾ ഉറപ്പാക്കണം.'), ('V', 'wide', 'സുരക്ഷിതമായ യാത്രയാണ് ഏറ്റവും പ്രധാനം.')],
 'ലൈഫ് ജാക്കറ്റ്\nസുരക്ഷ ഉറപ്പാക്കുക', topics.CTAS['school'][0], theme='faq',
 cap_ml='വിദ്യാർത്ഥികളുടെ സുരക്ഷയ്ക്കായി കൃത്യമായ അളവിലുള്ള ലൈഫ് ജാക്കറ്റുകൾ ലഭ്യമാണെന്ന് മുൻകൂട്ടി ഉറപ്പുവരുത്തുക. എണ്ണവും വിവരങ്ങളും ബോട്ട് ടീമിനെ അറിയിക്കുക. ട്രിപ്പ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Ensure proper-fitting life jackets are available for all students by sharing exact headcounts and ages in advance. Comment TRIP for trip details.',
 cap_mg='Kuttikalkkulla life jacketukal urappavuk. Ennavum detailsum nerathe parayuka. Kooduthal ariyan TRIP enn comment cheyyu.')

