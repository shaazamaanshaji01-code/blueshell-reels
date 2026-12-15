# route: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd189', 'lake_vs_canal', 'A', 'houseboat', 'വെമ്പനാട് കായലോ അതോ ഉൾനാടൻ തോടുകളോ?', [('A', 'wide', 'ബൈജൂ, ഹൗസ്ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ വെമ്പനാട് കായൽ ആണോ തോടുകളാണോ നല്ലത്?'), ('V', 'V', 'ലക്ഷ്മീ, രണ്ടും രണ്ട് അനുഭവമാണ്, വലിയ കായൽ കാണണോ അതോ നാട്ടിൻപുറം കാണണോ എന്ന് തീരുമാനിക്കണം.'), ('A', 'A', 'രണ്ടും കൂടെ ഒരേ യാത്രയിൽ കാണാൻ പറ്റില്ലേ?'), ('V', 'wide', 'പലപ്പോഴും വലിയ ബോട്ടുകൾക്ക് ചെറിയ തോടുകളിലേക്ക് കടക്കാൻ പ്രായോഗിക ബുദ്ധിമുട്ടുണ്ട്.'), ('V', 'V', 'അതുകൊണ്ട് നിങ്ങളുടെ ബോട്ട് എങ്ങോട്ടൊക്കെ പോകുമെന്ന് കൃത്യമായി ചോദിക്കണം.'), ('A', 'wide', 'എന്നാൽ റൂട്ട് ചോദിച്ചിട്ട് തന്നെ ബാക്കി കാര്യം തീരുമാനിക്കാം.')],
 'നിങ്ങളുടെ താല്പര്യം \n നേരത്തെ പറയൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് യാത്രയിൽ വലിയ കായലാണോ ചെറിയ തോടുകളാണോ നിങ്ങൾക്ക് ഇഷ്ടം? ഓരോ ബോട്ടിനും പോകാൻ കഴിയുന്ന റൂട്ടുകൾ വ്യത്യസ്തമാണ്. ബുക്കിംഗിന് മുൻപ് ഇത് ചോദിക്കൂ.',
 cap_en='Vembanad lake or narrow canals? Choose your Alleppey houseboat route based on what you want to see. Large boats might not enter small canals, so confirm first.',
 cap_mg='Vembanad lake aano narrow canals aano ishtam? Alleppey houseboat booking-nu mumb route ethokke ennu chodhikkuka.')

duo('rtd193', 'first_timer_route', 'A', 'homestay', 'ആദ്യമായി ഹൗസ്ബോട്ടിൽ പോകുന്നവർ അറിയാൻ', [('A', 'wide', 'ജോമോനേ, ആദ്യമായി ആലപ്പുഴയിൽ വരുമ്പോൾ ഏത് റൂട്ടാണ് തിരഞ്ഞെടുക്കേണ്ടത്?'), ('V', 'V', 'ടീനേ, സാധാരണയായി എല്ലാവരും വെമ്പനാട് കായലാണ് നോക്കാറുള്ളത്, പക്ഷെ തോടുകളും മനോഹരമാണ്.'), ('A', 'A', 'എല്ലാ ബോട്ടുകളും ഒരേ റൂട്ടിലാണോ പോകുന്നത്?'), ('V', 'wide', 'ഒരിക്കലുമല്ല. ബോട്ടിന്റെ വലിപ്പവും അന്നത്തെ സാഹചര്യവും അനുസരിച്ച് റൂട്ട് മാറും.'), ('V', 'V', 'മഴയോ അല്ലെങ്കിൽ വള്ളംകളിയോ ഉണ്ടെങ്കിൽ ചില റൂട്ടുകളിൽ നിയന്ത്രണം ഉണ്ടാകാം.'), ('A', 'wide', 'അപ്പോൾ റൂട്ടിനെ പറ്റി വ്യക്തമായ ഒരു ധാരണ ഉണ്ടാവുന്നത് നല്ലതാണ്.')],
 'ഗൾഫിലുള്ള സഹോദരന് \n ഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='ആദ്യമായി ഹൗസ്ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നവർക്ക് ഈ വിവരങ്ങൾ ഉപകരിക്കും. നാട്ടിൽ വരുമ്പോൾ യാത്ര പ്ലാൻ ചെയ്യുന്ന ഗൾഫിലുള്ള നിങ്ങളുടെ സഹോദരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='First time in an Alleppey houseboat? Routes are not fixed and can change due to weather or events. Send this to your brother in the Gulf planning a trip.',
 cap_mg='First time Alleppey varunnavar route-ine patti arinjirikkannam. Gulf-il ulla sahodharanu ithu ayachu kodukkuka.')
