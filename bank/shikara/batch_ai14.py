# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd068', 'two_hours_only', 'A', 'canal', 'രണ്ട് മണിക്കൂർ മാത്രം ഉണ്ടോ കായലിൽ?', [('A', 'wide', 'സുനിലേ, സമയം വളരെ കുറവാണെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'പ്രിയേ, വലിയ ബോട്ടുകൾക്ക് പോകുവാൻ പറ്റില്ലേ?'), ('A', 'A', 'ചെറിയ ബോട്ടുകൾ കനാലുകളിലേക്ക് പോകും.'), ('V', 'wide', 'കൃത്യമായ സമയം ചോദിച്ചു ഉറപ്പുവരുത്തുക.')],
 'സമയം മുൻകൂട്ടി ചോദിക്കുക\nവാട്സാപ്പിൽ എഴുതി വാങ്ങുക', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='സമയം കുറവുള്ള യാത്രകൾക്ക് ചെറിയ ബോട്ടുകൾ നല്ലതാണ്. റൂട്ട് വിവരങ്ങൾ മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Small boats are great for short trips. Ask for route details in advance. Share this info with your friends.',
 cap_mg='Samayam kuravulla yathrakalkku cheriya bottukal nallathanu. Route vivarangal munkutti chodichu manassilakkuka. Ee vivaram koottukarkku ayachu kodukku.')

duo('skd070', 'budget_visitor', 'A', 'homestay', 'ബോർഡിങ് പോയിന്റ് എവിടെയാണ്?', [('A', 'wide', 'ജോമോനേ, സ്ഥലം കൃത്യമായി അറിയാതെ എത്തരുത്.'), ('V', 'V', 'ടീനേ, ഏത് ജെട്ടിയിൽ നിന്നാണ് കയറേണ്ടത്?'), ('A', 'A', 'ബോട്ട് അനുസരിച്ച് ഇത് മാറും.'), ('V', 'wide', 'വാട്സാപ്പിൽ സ്ഥലം ചോദിച്ചു വാങ്ങുക.')],
 'ബോർഡിങ് പോയിന്റ് ചോദിക്കുക\nകൃത്യമായ സ്ഥലം അറിയുക', topics.CTAS['shikara'][0], theme='new',
 cap_ml='ബോർഡിങ് പോയിന്റ് എവിടെയെന്ന് യാത്രയ്ക്ക് മുൻപ് ചോദിച്ചറിയുക. ആശയക്കുഴപ്പം ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരം കൂടെ വരുന്നയാൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ask where the boarding point is before your trip. This helps avoid confusion. Share this with your companion.',
 cap_mg='Boarding point evideyennu yatraykku munpu chodichariyuka. Aashayakuzhappam ozhivakkan ithu sahayikkum. Ee vivaram koode varunnyalkku ayachu kodukku.')

duo('skd073', 'day_trip', 'A', 'hotellobby', 'എല്ലാ കാര്യങ്ങളും എഴുതി ചോദിച്ചോ?', [('A', 'wide', 'ജെയ്സൺ, വാക്കുകൾ മാറിപ്പോകാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'നീതൂ, എല്ലാ കാര്യങ്ങളും ഫോണിൽ ചോദിക്കാമോ?'), ('A', 'A', 'വാട്സാപ്പിൽ എഴുതി ചോദിക്കുന്നതാണ് നല്ലത്.'), ('V', 'wide', 'എല്ലാം വ്യക്തമായി ചോദിക്കുക.')],
 'എഴുതി ചോദിക്കുക\nവിവരങ്ങൾ ഉറപ്പാക്കുക', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='യാത്രയുമായി ബന്ധപ്പെട്ട സംശയങ്ങൾ എഴുതി ചോദിക്കുക. വാട്സാപ്പ് വഴി വിവരങ്ങൾ ചോദിച്ചു മനസ്സിലാക്കുന്നത് നല്ലാതാണ്. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ask doubts in writing regarding the trip. It is good to get details via WhatsApp. Share this info with your friends.',
 cap_mg='Yathrayumayi bandhappetta samshayangal ezhuthi chodikkuka. WhatsApp vazhi vivarangal chodichu manassilakkunnathu nallathanu. Ee vivaram ningalude koottukarkku ayachu kodukku.')

