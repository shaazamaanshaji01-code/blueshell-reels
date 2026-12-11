# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skt061', 'two_hours_only', 'A', 'canal', '3 കാര്യം:\nഷിക്കാര യാത്രക്ക്\nമുൻപ് അറിയാൻ', [('A', 'wide', 'സുനിലേ, സമയം വളരെ കുറവാണോ കായലിൽ പോകാൻ'), ('V', 'V', 'പ്രിയേ, രണ്ട് മണിക്കൂർ മാത്രം മതിയോ'), ('A', 'A', 'യാത്രാ സമയവും റൂട്ടും ചോദിച്ചു മനസ്സിലാക്കൂ'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങാൻ മറക്കരുത്')],
 'കൃത്യമായ സമയം\nചോദിച്ചുറപ്പിക്കുക', topics.CTAS['shikara'][0], theme='tip',
 cap_ml='കുറഞ്ഞ സമയമുള്ള യാത്രകൾക്ക് ഷിക്കാര നല്ലതാണ്. ബോർഡിങ് പോയിന്റും സമയവും കൃത്യമായി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരങ്ങൾ വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് എപ്പോഴും സുരക്ഷിതമാണ്.',
 cap_en='Shikara rides are great for short visits. Always ask for exact timings and boarding points in advance. Getting details confirmed on WhatsApp helps avoid any confusion later.',
 cap_mg='Kuranja samayamulla yathrakalkku shikara nallathaanu. Boarding pointum samayavum chodhichu manassilakkuka. ee vivarangal whatsappil ezhuthi vangunnathu nallathaanu.')

duo('skd063', 'elders_short', 'B', 'balcony', 'മുതിർന്നവർ കൂടെ\nഉണ്ടോ യാത്രയിൽ?', [('A', 'wide', 'വിവേക്, കുടുംബത്തിലെ മുതിർന്നവരും ഒപ്പമുണ്ടോ'), ('V', 'V', 'അമ്മൂ, ബോർഡിങ് പോയിന്റ് എളുപ്പമുള്ളതാണോ'), ('A', 'A', 'യാത്ര തുടങ്ങും മുൻപ് ഇക്കാര്യം നോക്കൂ'), ('V', 'wide', 'സുരക്ഷ ഉറപ്പാക്കാൻ ശ്രദ്ധിക്കുക')],
 'സുരക്ഷിതമായ ബോർഡ്\nചെയ്യാൻ നോക്കൂ', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='മുതിർന്നവർ ഒപ്പമുള്ള യാത്രകളിൽ ബോർഡിങ് പോയിന്റ് വളരെ പ്രധാനമാണ്. കയറാനും ഇറങ്ങാനും എളുപ്പമുള്ള സ്ഥലങ്ങൾ തിരഞ്ഞെടുക്കുക. എല്ലാവർക്കും സുരക്ഷ ഉറപ്പാക്കുക.',
 cap_en='Travelling with elders requires choosing accessible boarding points. Make sure boarding and deboarding are smooth and safe for everyone involved.',
 cap_mg='Muthirndavar oppamulla yathrakalil boarding point valiya pradhanamanu. Kayaranum iranganum eluppamulla sthalangal therijedukkuka. Ellavarkkum suraksha urappakkuka.')
