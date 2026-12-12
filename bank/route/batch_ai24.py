# route: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rtd102', 'lake_vs_canal', 'A', 'houseboat', 'കായലാണോ തോടാണോ\nകൂടുതൽ കാണുന്നത്?', [('A', 'wide', 'ബൈജൂ, എല്ലാ ബോട്ടും ചെറിയ തോടുകളിലൂടെ പോകുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഇല്ല, ബോട്ടിന്റെ വലിപ്പം അനുസരിച്ച് റൂട്ട് മാറും.'), ('A', 'A', 'വലിയ കായലാണോ തോടാണോ എന്ന് മുൻകൂട്ടി ചോദിക്കണം.'), ('V', 'wide', 'റൂട്ട് വിവരങ്ങൾ വാട്സ്ആപ്പിൽ എഴുതി വാങ്ങണം.')],
 'റൂട്ട് ചോദിക്കൂ\nവ്യക്തത വരുത്തൂ', topics.CTAS['route'][0], theme='faq',
 cap_ml='ഹൗസ് ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുമ്പോൾ വഴി കൃത്യമായി അറിയേണ്ടതുണ്ട്. കായലാണോ തോടുകളാണോ കാണുന്നത് എന്ന് മുൻകൂട്ടി ചോദിക്കാം. വിവരങ്ങൾ വാട്സ്ആപ്പിൽ മെസ്സേജായി വാങ്ങാൻ ഓർക്കുക. റൂട്ടിനെക്കുറിച്ച് സംശയമുണ്ടോ?',
 cap_en='Learn about houseboat routes in Alleppey backwaters. Check whether the trip covers large lakes or narrow canals in advance. Get all route details confirmed in writing on WhatsApp. Are you planning a backwater trip soon?',
 cap_mg='Houseboat trip plan cheyyumbol route urappakkanam. Valiya kayal ano cheriya thodukal ano enn ariyanam. WhatsApp-il details mezhuthivanguka. Route-ine patti enthengilum doubts undo?')

duo('rtd105', 'lake_vs_canal', 'B', 'balcony', 'ആലപ്പുഴ പോകുന്നവരോട്\nഇത് പറയൂ', [('A', 'wide', 'വിവേക്, മഴക്കാലത്തും വള്ളംകളി ദിവസങ്ങളിലും റൂട്ട് ഒന്നുതന്നെയാണോ?'), ('V', 'V', 'അമ്മൂ, ഇല്ല, അത്തരം ദിവസങ്ങളിൽ വഴി മാറാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'യാത്ര പോകുന്ന ദിവസത്തെ റൂട്ട് പ്രത്യേകം ചോദിക്കണം.'), ('V', 'wide', 'സംശയങ്ങൾ വാട്സ്ആപ്പിൽ ചോദിച്ച് തീർക്കുക.')],
 'യാത്ര പോകുന്ന കൂട്ടുകാരന്\nഇത് അയച്ചുകൊടുക്കൂ', topics.CTAS['route'][0], theme='crm',
 cap_ml='മഴക്കാലത്തും മറ്റ് പ്രത്യേക ദിവസങ്ങളിലും ബോട്ട് റൂട്ടുകളിൽ മാറ്റം വരാം. യാത്ര പ്ലാൻ ചെയ്യുന്നതിന് മുൻപ് ഇക്കാര്യം ചോദിച്ചു ഉറപ്പിക്കുക. സുഗമമായ യാത്രയ്ക്ക് വാട്സ്ആപ്പിൽ വിവരങ്ങൾ വാങ്ങുക. യാത്ര പ്ലാൻ ചെയ്യുന്ന കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='Routes may vary during monsoon or special boat race days. Always ask about the exact coverage planned for your trip date. Confirm all details on WhatsApp. Send this to a friend planning a trip to Alleppey.',
 cap_mg='Mazhakkalavum boat race ullappozhum route maaramsadhyatha undu. Yathra divasathe route chodichu manassilakkuka. Details WhatsApp-il vaanguka. Yathra plan cheyyunna koottukaranu ithu ayachukodukkoo.')
