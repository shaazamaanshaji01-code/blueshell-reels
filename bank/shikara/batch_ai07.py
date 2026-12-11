# shikara: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('skd035', 'two_hours_only', 'B', 'jetty', 'രണ്ട് മണിക്കൂർ സമയം മാത്രമുള്ള യാത്ര,\nഎങ്ങനെ പ്ലാൻ ചെയ്യും?', [('A', 'wide', 'അജ്മലേ, ചെറിയ സമയത്തേക്ക് എന്ത് ചെയ്യും?'), ('V', 'V', 'ഫാത്തിമാ, എത്ര സമയം യാത്ര കിട്ടുമെന്ന് നോക്കിക്കോ?'), ('A', 'A', 'റൈഡ് സമയം മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക.'), ('V', 'wide', 'കൃത്യമായ സമയം ചോദിച്ചുറപ്പിക്കുന്നത് നന്ന്.')],
 'സമയം ചോദിച്ചറിയുക\nകൃത്യമായി പ്ലാൻ ചെയ്യുക', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='ചെറിയ യാത്രകൾക്ക് സമയം വളരെ പ്രധാനമാണ്. ബോർഡിങ് സമയവും ദൈർഘ്യവും മുൻകൂട്ടി ചോദിക്കുക. സുഹൃത്തുക്കൾക്ക് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='Time management is crucial for short trips. Always ask about the duration in advance. Share this with your friends.',
 cap_mg='Short tripukalku samayam romba important aanu. Duration munkootti chodikkanam. Share this with your friends.')

duo('skd037', 'budget_visitor', 'A', 'homestay', 'ബോർഡിങ് പോയിന്റ് ഏതാണെന്ന്\nതീരുമാനിച്ചോ?', [('A', 'wide', 'ജോമോനേ, യാത്ര എവിടെ നിന്നാണ് തുടങ്ങേണ്ടത്?'), ('V', 'V', 'ടീനേ, കൃത്യമായ സ്ഥലം ഏതാണെന്ന് സംശയമുണ്ടോ?'), ('A', 'A', 'ബോർഡിങ് പോയിന്റ് ഏതെന്ന് വ്യക്തമായി ചോദിക്കുക.'), ('V', 'wide', 'വാട്സാപ്പിൽ വിവരങ്ങൾ എഴുതി വാങ്ങാൻ മറക്കരുത്.')],
 'സ്ഥലം ചോദിക്കുക\nഉറപ്പുവരുത്തുക', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='ബോർഡിങ് പോയിന്റ് എവിടെയാണെന്ന് മുൻകൂട്ടി ചോദിച്ചു മനസ്സിലാക്കുക. തെറ്റിദ്ധാരണകൾ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും. സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Always confirm the boarding point in advance to avoid confusion. Get it in writing. Send this to your friends.',
 cap_mg='Boarding point evideyannu munkootti chodikkanam. Get it in writing on WhatsApp. Send this to your friends.')

duo('skd039', 'elders_short', 'B', 'jetty', 'മുതിർന്നവർ ഒപ്പം ഉണ്ടോ,\nശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെ?', [('A', 'wide', 'അജ്മലേ, കയറാനും ഇറങ്ങാനും ബുദ്ധിമുട്ടാണോ?'), ('V', 'V', 'ഫാത്തിമാ, സുരക്ഷയ്ക്ക് എന്തൊക്കെയാണ് വേണ്ടത്?'), ('A', 'A', 'എല്ലാവർക്കും ലൈഫ് ജാക്കറ്റ് ഉണ്ടെന്ന് ഉറപ്പാക്കുക.'), ('V', 'wide', 'സൂക്ഷ്മതയോടെ മാത്രം ബോർഡിൽ കയറുക.')],
 'സുരക്ഷ പ്രധാനം\nശ്രദ്ധയോടെ യാത്ര', topics.CTAS['shikara'][0], theme='faq',
 cap_ml='മുതിർന്നവർ ഒപ്പം യാത്ര ചെയ്യുമ്പോൾ ആവശ്യമായ സുരക്ഷാ മുൻകരുതലുകൾ എടുക്കുക. ലൈഫ് ജാക്കറ്റ് നിർബന്ധമായും ധരിക്കുക. ഇത് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Take proper safety precautions when traveling with elders. Ensure life jackets for everyone. Share this with your friends.',
 cap_mg='Muthirnavarumayi yathra cheyumbol safety precautions edukkanam. Ensure life jackets for all. Share this with your friends.')

duo('skd041', 'day_trip', 'A', 'jetty', 'ആദ്യം യാത്ര തുടങ്ങുമ്പോൾ\nഇത് ഓർക്കുക', [('A', 'wide', 'അജ്മലേ, പെട്ടെന്ന് പ്ലാൻ ചെയ്യുമ്പോൾ തെറ്റാറുണ്ടോ?'), ('V', 'V', 'ഫാത്തിമാ, ഏറ്റവും പ്രധാനം എന്താണ്?'), ('A', 'A', 'ഓരോ കാര്യവും കൃത്യമായി ചോദിക്കുക.'), ('V', 'wide', 'വാട്സാപ്പ് വഴി വിവരങ്ങൾ ഉറപ്പിക്കുക.')],
 'വിവരങ്ങൾ തേടുക\nസുരക്ഷിതരാവുക', topics.CTAS['shikara'][0], theme='crm',
 cap_ml='ബിസിനസ് കാര്യങ്ങൾക്കായി നാളെ പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന്, ഈ യാത്ര വിവരങ്ങൾ വലിയ സഹായമാകും. ഈ റീൽ അവന് ഉടൻ അയച്ചു കൊടുക്കൂ.',
 cap_en='For a friend starting a shop tomorrow, these travel details will be very helpful. Send this reel to him right away.',
 cap_mg='Business-kkayi naleyu shop thudangunna frindinu, ee travel details romba help aakum. Send this reel to him right away.')

