# group: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('grd305', 'bachelor_trip', 'B', 'hotellobby', 'ബാച്ചിലർ ഗ്രൂപ്പിന് പാട്ട് വെക്കാമോ?', [('A', 'wide', 'ജെയ്സൺ, ബാച്ചിലർ ഗ്രൂപ്പിന് ഹൗസ്ബോട്ടിൽ പാട്ട് വെക്കാൻ പറ്റുമോ?'), ('V', 'V', 'നീതൂ, ചില ബോട്ടുകളിൽ പാട്ട് വെക്കാൻ അനുവാദമില്ല.'), ('A', 'A', 'അത് എന്തുകൊണ്ടാണ് അങ്ങനെ പറയുന്നത്?'), ('V', 'wide', 'മറ്റു യാത്രക്കാരുടെ സമാധാനം കണക്കിലെടുത്താണ് നിയമങ്ങൾ.'), ('V', 'V', 'ആദ്യം തന്നെ ഇത് ചോദിച്ചു മനസ്സിലാക്കണം.'), ('A', 'wide', 'ഞങ്ങൾ ബുക്ക് ചെയ്യുന്നതിന് മുൻപ് ഇത് ചോദിക്കാം.')],
 'പാട്ട് വെക്കുന്ന കാര്യം\nആദ്യം തന്നെ ചോദിക്കുക.', topics.CTAS['group'][0], theme='faq',
 cap_ml='ബാച്ചിലർ ഗ്രൂപ്പുകൾ ആലപ്പുഴ ഹൗസ്ബോട്ടിൽ പോകുമ്പോൾ പാട്ട് വെക്കാമോ? ഈ വീഡിയോ രാഹുലിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Can bachelor groups play music in Alleppey houseboats? Send this video to Rahul.',
 cap_mg='Bachelor groups Alleppey housebottil pokumbozhum pattu vekkamo? Ee video Rahulinu ayachu kodukku.')

