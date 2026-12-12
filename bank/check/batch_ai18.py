# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd073', 'far_away_booker', 'A', 'balcony', 'ദൂരെ നിന്നെയാണോ ബുക്കിംഗ് ചെയ്യുന്നത്?', [('A', 'wide', 'വിവേക്, നാട്ടിൽ അല്ലാത്തതിനാൽ നേരിട്ട് കാണാൻ പറ്റില്ലല്ലോ.'), ('V', 'V', 'അമ്മൂ, അഡ്വാൻസ് നൽകും മുൻപ് എന്തൊക്കെ ഉറപ്പാക്കണം?'), ('A', 'A', 'ആർക്കാണ് പണം നൽകുന്നത് എന്ന് രേഖ വേണം.'), ('V', 'wide', 'ദൂരെയായാലും കാര്യങ്ങൾ വ്യക്തമായിരിക്കണം.')],
 'രസീത് വാങ്ങുക\nപേടി ഒഴിവാക്കുക', topics.CTAS['check'][0], theme='faq',
 cap_ml='ദൂരെ സ്ഥലങ്ങളിൽ നിന്ന് ബുക്ക് ചെയ്യുമ്പോൾ പണം നൽകുന്നതിലും രസീത് വാങ്ങുന്നതിലും ശ്രദ്ധിക്കുക. അഡ്വാൻസ് തുക ആർക്ക് നൽകുന്നു എന്ന് ഉറപ്പാക്കുക. ദൂരെ നിന്നു ബുക്ക് ചെയ്തവർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Booking from far away? Be extra careful about advance payments and getting receipts. Send this to friends booking from a distance.',
 cap_mg='Doore sthalangalil ninnu book cheyyumbol panam nalkunnathilum receipt vangunnathilum shraddikkuka. Advance thuka aarkku nalkunnu ennu urappakkuka. Doore ninnu book cheythavarkku ithu ayachu kodukkoo.')
