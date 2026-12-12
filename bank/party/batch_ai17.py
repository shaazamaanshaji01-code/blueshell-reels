# party: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ptd076', 'anniversary', 'B', 'sunset', 'ആനിവേഴ്സറി ഡെക്കറേഷൻ ആരാണ് ചെയ്യുക?\nതെറ്റിധാരണ ഒഴിവാക്കാൻ നോക്കൂ.', [('A', 'wide', 'ലിജോ, ഡെക്കറേഷൻ ബോട്ട് നൽകും എന്ന് കരുതി.'), ('V', 'V', 'രശ്മീ, ആര് ചെയ്യും എന്ന് ചോദിക്കാൻ മറന്നു.'), ('A', 'A', 'ഓപ്പറേറ്ററോട് മുൻകൂട്ടി സംസാരിക്കണം.'), ('V', 'wide', 'ഓരോ ബോട്ടിന്റെ രീതികൾ മാറും.')],
 'ഡെക്കറേഷൻ ആര്?\nചോദിച്ചു വ്യക്തമാക്കുക.', topics.CTAS['party'][0], theme='faq',
 cap_ml='ആനിവേഴ്സറിക്ക് ഡെക്കറേഷൻ ആര് ചെയ്യുമെന്ന് ഓപ്പറേറ്ററോട് ചോദിക്കണം. ഓരോ ബോട്ടിനും നിയമങ്ങൾ വ്യത്യാസപ്പെടാം. ഈ വിവരം കൂട്ടുകാർക്ക് പങ്കുവെക്കൂ.',
 cap_en='Ask the operator who does the decoration for anniversaries. Rules vary by boat. Share this information with friends.',
 cap_mg='Anniversarykku decoration aar cheyyumenn operatorod chodikkanam. Oro bottinum niyamangal vyathyasappadam. Ee vivaram suhruthukalkku pankuvekku.')

duo('ptd078', 'reunion', 'B', 'jetty', 'കൂട്ടുകാരുടെ ഒത്തുകൂടൽ യാത്ര?\nമെനുവിനെക്കുറിച്ച് അറിയേണ്ടത്.', [('A', 'wide', 'അജ്മലേ, ഭക്ഷണം ആര് തരും എന്നറിയില്ല.'), ('V', 'V', 'ഫാത്തിമാ, മെനു മുൻകൂട്ടി ചോദിക്കാറുണ്ടോ?'), ('A', 'A', 'ഓരോ ദിവസത്തെയും മെനു മാറും.'), ('V', 'wide', 'വാട്സാപ്പിൽ ലിസ്റ്റ് വാങ്ങി വെക്കുക.')],
 'മെനു വിവരങ്ങൾ?\nചോദിച്ചുറപ്പിക്കുക.', topics.CTAS['party'][0], theme='faq',
 cap_ml='ഒത്തുകൂടൽ യാത്രകളിൽ ഭക്ഷണം പ്രധാനമാണ്. മെനുവിനെക്കുറിച്ച് ഓപ്പറേറ്ററോട് ചോദിച്ചുറപ്പിക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Food is important for reunion trips. Confirm the menu with the operator. Send this information to friends.',
 cap_mg='Othukoodal yathrakalil bhakshanam pradhanamanu. Menuvinekkurichu operatorod chodichurappikkuka. Ee vivaram suhruthukalkku ayachu kodukku.')
