# check: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ckd114', 'online_booker', 'B', 'jetty', 'വാട്സാപ്പിൽ കാര്യങ്ങൾ സംസാരിക്കുമ്പോൾ', [('A', 'wide', 'അജ്മലേ, എല്ലാം വാക്കാലേ സംസാരിച്ചു തീർത്തോ?'), ('V', 'V', 'ഫാത്തിമാ, പിന്നീട് എന്തെങ്കിലും മാറ്റം വന്നാലോ?'), ('A', 'A', 'ഉൾപ്പെടുന്ന കാര്യങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങണം.'), ('V', 'wide', 'എഴുതി വാങ്ങിയാൽ പിന്നീട് തർക്കങ്ങൾ ഒഴിവാക്കാം.')],
 'വാക്കുകൾ മാറിയേക്കാം,\nഎഴുത്ത് സുരക്ഷിതം.', topics.CTAS['check'][0], theme='crm',
 cap_ml='വാട്സാപ്പിൽ കാര്യങ്ങൾ സംസാരിക്കുമ്പോൾ എല്ലാം എഴുതി വാങ്ങാൻ ശ്രദ്ധിക്കുക. ഇത് യാത്രയിൽ ഉണ്ടാകുന്ന ആശയക്കുഴപ്പം ഒഴിവാക്കും. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Get everything in writing on WhatsApp while discussing. This avoids confusion during the trip. Send this to your friends.',
 cap_mg='WhatsApp-il karyangal samsarikumbo ellam ezhuthi vanguk. Send this to your friends.')

duo('ckd118', 'first_booking', 'B', 'balcony', 'കുട്ടികളുമായി യാത്ര പോകുമ്പോൾ', [('A', 'wide', 'വിവേക്, എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് കിട്ടുമോ?'), ('V', 'V', 'അമ്മൂ, കുട്ടികളുടെ സൈസ് ജാക്കറ്റ് ഉണ്ടോ?'), ('A', 'A', 'എല്ലാവർക്കും വേണ്ടിയുള്ള ജാക്കറ്റുകൾ ഉറപ്പാക്കണം.'), ('V', 'wide', 'സുരക്ഷയ്ക്ക് മുൻഗണന നൽകുക എന്നതാണ് പ്രധാനം.')],
 'സുരക്ഷ ഉറപ്പാക്കാൻ\nലൈഫ് ജാക്കറ്റ് വേണം.', topics.CTAS['check'][0], theme='faq',
 cap_ml='കുട്ടികൾ ഉൾപ്പെടെ എല്ലാവർക്കും ആവശ്യമായ സൈസിലുള്ള ലൈഫ് ജാക്കറ്റുകൾ ഉണ്ടെന്ന് യാത്രയ്ക്ക് മുൻപ് ഉറപ്പാക്കുക. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ensure life jackets of proper sizes for everyone including kids before the trip. Send this to your friends.',
 cap_mg='Kuttikal ulപ്പെടെ ellavarkkum life jacket undennu urappakkuk. Send this to your friends.')
