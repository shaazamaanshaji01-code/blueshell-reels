# corp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cpd164', 'award_trip', 'B', 'veranda', 'അവാർഡ് ട്രിപ്പിൽ ആഹാരം എങ്ങനെ?', [('A', 'wide', 'ബാലാ, അവാർഡ് ട്രിപ്പിൽ ആഹാരം എങ്ങനെ?'), ('V', 'V', 'ശാന്തേ, അത് ഓരോ ബോട്ടിന്റെയും മെനു അനുസരിച്ച് മാറും.'), ('A', 'A', 'ഞങ്ങൾക്ക് പ്രത്യേക മെനു വേണമെങ്കിലോ?'), ('V', 'wide', 'ബുക്കിംഗ് സമയത്ത് തന്നെ ആഹാര ആവശ്യങ്ങൾ വ്യക്തമാക്കണം.'), ('V', 'V', 'എല്ലാം വാട്സാപ്പിൽ എഴുതി വാങ്ങി ഉറപ്പാക്കുക.'), ('A', 'wide', 'ഞാൻ ഇക്കാര്യം മാനേജ്മെന്റിനോട് പറയാം.')],
 'ആഹാര ആവശ്യങ്ങൾ മുൻകൂട്ടി\nപറഞ്ഞുറപ്പിക്കുക', topics.CTAS['corp'][0], theme='faq',
 cap_ml='അവാർഡ് ട്രിപ്പുകളിൽ ആഹാര ആവശ്യങ്ങൾ ബോട്ട് അനുസരിച്ച് മാറാറുണ്ട്. അതിനാൽ ബുക്കിംഗ് സമയത്ത് തന്നെ മെനുവും മറ്റ് കാര്യങ്ങളും ചോദിച്ചു മനസ്സിലാക്കുക. ഇത്തരം യാത്രകൾ പ്ലാൻ ചെയ്യാറുണ്ടോ?',
 cap_en='Food needs in award trips vary by boat. So ask and understand the menu at the time of booking. Do you plan such trips often?',
 cap_mg='Award tripukalil food needs boat anusarichu maaraarundu. Athinaal booking samayathu thanne menu um matru karyangalum chodhichu manassilakkauka. Ithuthoru yaathrakal plan cheyyaarundo?')

duo('cpd166', 'startup_team', 'A', 'houseboat', 'ടീം ഔട്ടിംഗിൽ സെഷനുകൾ ഉണ്ടോ?', [('A', 'wide', 'ബൈജൂ, ടീം ഔട്ടിംഗിൽ സെഷനുകൾ ഉണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, ചില ബോടുകളിൽ ചെറിയ മീറ്റിംഗുകൾക്ക് സൗകര്യമുണ്ടാകും.'), ('A', 'A', 'അത് എങ്ങനെയുറപ്പുവരുത്താം?'), ('V', 'wide', 'ആവശ്യമായ സൗകര്യങ്ങളെക്കുറിച്ച് ബുക്കിംഗിന് മുൻപ് ചോദിക്കുക.'), ('V', 'V', 'എല്ലാ കാര്യങ്ങളും എഴുതി വാങ്ങി ഉറപ്പാക്കുക.'), ('A', 'wide', 'ഞാൻ അടുത്ത മീറ്റിംഗിൽ ഇത് ചർച്ച ചെയ്യാം.')],
 'സെഷനുകൾ പ്ലാൻ ചെയ്യുമ്പോൾ\nമുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക', topics.CTAS['corp'][0], theme='new',
 cap_ml='ടീം ഔട്ടിംഗിനിടയിൽ മീറ്റിംഗുകളോ സെഷനുകളോ ഉണ്ടെങ്കിൽ അവയ്ക്കുള്ള സൗകര്യങ്ങളെക്കുറിച്ച് മുൻകൂട്ടി ചോദിക്കുക. ബോട്ടുകളുടെ സൗകര്യങ്ങൾ വ്യത്യസ്തമായിരിക്കും.',
 cap_en='If there are meetings or sessions during the team outing, ask about the facilities in advance. Boat facilities may vary.',
 cap_mg='Team outinginidayil meetingso sessionso undengil avaykkulla soukaryangaleppatri munkootti chodhikkuka. Boatukalude soukaryangal vyathyasthamaayirikkum.')

