# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd052', 'first_booking', 'B', 'jetty', 'പണം കൊടുക്കും മുൻപ് ഇത് ചോദിച്ചോ?', [('A', 'wide', 'അജ്മലേ, എന്തൊക്കെയാണ് ഉൾപ്പെടുന്നത് എന്ന് അറിയാമോ?'), ('V', 'V', 'ഫാത്തിമാ, അതൊക്കെ എങ്ങനെ അറിയാനാണ്?'), ('A', 'A', 'വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങുക.'), ('V', 'wide', 'പിന്നീടുള്ള തർക്കങ്ങൾ ഒഴിവാക്കാം തീർച്ചയായും.')],
 'വാക്കുകൾക്ക് വിലയില്ല,\nഎഴുത്ത് കരുത്തുറ്റത്.', topics.CTAS['check'][0], theme='crm',
 cap_ml='പണം നൽകുന്നതിന് മുൻപ് എന്തൊക്കെ ഉൾപ്പെടുന്നു എന്ന് വാട്സാപ്പിൽ എഴുതി ചോദിച്ചു വാങ്ങുക. പിന്നീട് തെറ്റിദ്ധാരണകൾ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും.',
 cap_en='Get all inclusions in writing on WhatsApp before making any advance payment to avoid confusion later.',
 cap_mg='Panam nalkum munpu enthellam ulppedunnu ennu whatsapp-il ezhuthi chodichu vanguka. Pinne tharkkangal ozhivakkum.')

duo('ckd053', 'burned_before', 'B', 'canal', 'അഡ്വാൻസ് നൽകിയ ശേഷം ടെൻഷൻ ആണോ?', [('A', 'wide', 'സുനിലേ, ആർക്കാണ് പണം നൽകുന്നത് എന്ന് ഉറപ്പാണോ?'), ('V', 'V', 'പ്രിയേ, അത് എങ്ങനെ ഉറപ്പുവരുത്തും?'), ('A', 'A', 'രസീത് ചോദിച്ചു വാങ്ങി സൂക്ഷിക്കുക.'), ('V', 'wide', 'സുരക്ഷിതമായി യാത്ര ആസ്വദിക്കാൻ ഇത് സഹായിക്കും.')],
 'രസീത് ചോദിക്കൂ,\nസുരക്ഷിതരായിരിക്കൂ.', topics.CTAS['check'][0], theme='new',
 cap_ml='അഡ്വാൻസ് നൽകിയ ശേഷം കൃത്യമായ രസീത് ചോദിച്ചു വാങ്ങുക. ആർക്കാണ് പണം നൽകുന്നത് എന്ന് ഉറപ്പുവരുത്തേണ്ടത് അത്യാവശ്യമാണ്.',
 cap_en='Always ask for a receipt after paying the advance amount and confirm to whom the payment is made.',
 cap_mg='Advance nalkiya sesham krishtamaya raseeth chodichu vanguka. Aarkkanu panam nalkunnathu ennu urappu varuthuka.')
