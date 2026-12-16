# check: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd209', 'burned_before', 'A', 'balcony', 'ഫോട്ടോ കാണുമ്പോൾ പഴയ ബോട്ട് ആണോ?', [('A', 'wide', 'വിവേക്, ഹൗസ്ബോട്ട് ഫോട്ടോയിൽ കാണുന്ന പോലെ ആയിരിക്കുമോ?'), ('V', 'V', 'അമ്മൂ, ചിലപ്പോൾ വ്യത്യാസം വരാം, ബുക്ക് ചെയ്യും മുൻപ് വിഡിയോ ചോദിക്കണം.'), ('A', 'A', 'പഴയ ഫോട്ടോസ് ആണെങ്കിലോ?'), ('V', 'wide', 'അതുകൊണ്ട് നിലവിലുള്ള പുതിയ വിഡിയോ വാട്സാപ്പിൽ അയക്കാൻ പറയണം.'), ('V', 'V', 'മുറികളും ശുചിമുറിയും വൃത്തിയുള്ളതാണെന്ന് ഉറപ്പാക്കാം.'), ('A', 'wide', 'ഇനി വിഡിയോ കണ്ടിട്ട് ബുക്ക് ചെയ്യാം.')],
 'വിഡിയോ ഉറപ്പാക്കൂ\nയാത്ര നന്നാക്കൂ', topics.CTAS['check'][0], theme='faq',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്കിംഗ് നടത്തുമ്പോൾ പഴയ ഫോട്ടോസ് കണ്ട് അമളി പറ്റരുത്. നിലവിലുള്ള വിഡിയോ വാട്സാപ്പിൽ വാങ്ങി ബോട്ടിന്റെ വൃത്തി ഉറപ്പാക്കാം. ഏതെല്ലാം കാര്യങ്ങളാണ് ചോദിക്കേണ്ടത്?',
 cap_en='Avoid surprises on your Alleppey houseboat trip by asking for recent videos before booking. Make sure to confirm actual photos and cleanliness over WhatsApp. Have you checked your boat details?',
 cap_mg='Alappuzha houseboat booking ചെയ്യുമ്പോൾ recent video ചോദിക്കാൻ മറക്കരുത്. Clarify everything on WhatsApp before booking. What questions do you usually ask?')

duo('ckd213', 'far_away_booker', 'B', 'home', 'അഡ്വാൻസ് പണം കൊടുത്താൽ രസീത് കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, അഡ്വാൻസ് കൊടുത്താൽ അത് സുരക്ഷിതമാണോ?'), ('V', 'V', 'സ്നേഹേ, പണം അയച്ചു കഴിഞ്ഞാൽ കൃത്യമായി രസീത് വാങ്ങി വെക്കണം.'), ('A', 'A', 'ആർക്കാണ് പണം അയക്കേണ്ടത്?'), ('V', 'wide', 'ആർക്കാണ് അയക്കുന്നത് എന്ന് സ്ഥിരീകരിച്ച് ബാങ്ക് വിവരങ്ങൾ വാട്സാപ്പിൽ വാങ്ങണം.'), ('V', 'V', 'അഡ്വാൻസ് തുകയും ബുക്കിംഗ് വിവരങ്ങളും രസീതിൽ ഉണ്ടാകണം.'), ('A', 'wide', 'രസീത് വാങ്ങാതെ ഇനി പണം നൽകില്ല.')],
 'രസീത് ഉറപ്പാക്കൂ\nപണം സുരക്ഷിതമാക്കൂ', topics.CTAS['check'][0], theme='crm',
 cap_ml='ആലപ്പുഴ ഹൗസ്ബോട്ട് ബുക്കിംഗ് നടത്തുമ്പോൾ അഡ്വാൻസ് പണം നൽകിയാൽ രസീത് ചോദിച്ചു വാങ്ങാൻ മറക്കരുത്. ബാങ്ക് അക്കൗണ്ട് വിവരങ്ങളും വാട്സാപ്പിൽ സൂക്ഷിക്കുക. അഡ്വാൻസ് നൽകുമ്പോൾ രസീത് വാങ്ങാറുണ്ടോ?',
 cap_en='Ensure you get a receipt after paying an advance for your Alleppey houseboat trip. Always clear account details via WhatsApp for safe booking. Have you requested written receipts?',
 cap_mg='Advance payment ചെയ്യുമ്പോൾ receipt വാങ്ങി വെക്കാൻ മറക്കരുത്. Confirm payment details on WhatsApp. Do you save receipts?')
