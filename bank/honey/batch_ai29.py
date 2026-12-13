# honey: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hnd150', 'nri_couple', 'B', 'balcony', 'ഹണിമൂൺ യാത്രയിൽ ഈ 3 കാര്യം ചോദിക്കണം', [('A', 'wide', 'വിവേക്, ഹണിമൂൺ യാത്രയ്ക്ക് ബോട്ട് ബുക്ക് ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'അമ്മൂ, സമയം, റൂം, ഭക്ഷണം ഇവയൊക്കെ നേരത്തെ ചോദിച്ചാൽ പോരേ?'), ('A', 'A', 'എസി പ്രവർത്തിക്കുന്ന സമയം, ബോട്ട് പ്രൈവറ്റ് ആണോ, റൂട്ട് എന്നിവ വ്യക്തമാക്കണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും വാട്സാപ്പ് സന്ദേശമായി വാങ്ങുന്നത് സുരക്ഷിതമാണ്.')],
 'എല്ലാ കാര്യങ്ങളും\nവാട്സാപ്പിൽ എഴുതി വാങ്ങൂ', topics.CTAS['honey'][0], theme='new',
 cap_ml='ഹൗസ്ബോട്ട് യാത്രയ്ക്ക് ഇറങ്ങും മുൻപ് എസി സമയം, സ്വകാര്യത, റൂട്ട് എന്നിവ കൃത്യമായി ചോദിക്കണം. വാട്സാപ്പിൽ സന്ദേശമായി ഉറപ്പ് വാങ്ങുന്നത് നല്ലതാണ്. നിങ്ങൾ ബുക്കിംഗിന് മുൻപ് കാര്യങ്ങൾ ചോദിക്കാറുണ്ടോ?',
 cap_en='Before booking a honeymoon houseboat, verify AC operational hours, boat privacy, and cruise routes. Keep all discussions documented in WhatsApp messages. Do you usually verify these details before booking?',
 cap_mg='Houseboat yaathraykku irangum munpu AC samayam, swakaaryatha, route enniva krithyamaayi chodikkanam. WhatsApp-il message-aayi urappu vaangunnathu nallathaannu. Ningal booking-nu munpu kaaryangal chodikkaarundo?')
