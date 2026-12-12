# school: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('scd063', 'pta_planner', 'A', 'veranda', 'പിടിഎ ട്രിപ്പിൽ\nഇത് നിർബന്ധമാണോ?', [('A', 'wide', 'ബാലാ, സ്കൂൾ അതോറിറ്റിയുടെ അനുമതി കത്തുകൾ ആവശ്യമുണ്ടോ?'), ('V', 'V', 'ശാന്തേ, തീർച്ചയായും, അത് നിർബന്ധമായ കാര്യമാണ്.'), ('A', 'A', 'സ്ഥാപനം ആവശ്യപ്പെടുന്ന അനുമതി പത്രങ്ങൾ വാങ്ങിയിരിക്കണം.'), ('V', 'wide', 'ഡെക്കിൽ കുട്ടികളെ എപ്പോഴും അധ്യാപകർ ശ്രദ്ധിക്കുകയും വേണം.')],
 'അനുമതി പത്രങ്ങൾ വാങ്ങൂ\nസുരക്ഷിത യാത്ര ഉറപ്പാക്കൂ', topics.CTAS['school'][0], theme='new',
 cap_ml='സ്കൂൾ യാത്രകൾക്ക് സ്കൂൾ മാനേജ്മെന്റ് ആവശ്യപ്പെടുന്ന പെർമിഷൻ ലെറ്ററുകൾ നിർബന്ധമാണ്. കുട്ടികൾ ഡെക്കിൽ ഉള്ളപ്പോൾ എപ്പോഴും ശ്രദ്ധ വേണം. നിങ്ങളുടെ അടുത്ത പിടിഎ ട്രിപ്പ് എപ്പോഴാണ്?',
 cap_en='Permission letters required by the institution are mandatory for school trips. Always supervise students on the deck. When is your next PTA trip?',
 cap_mg='School yaathrakalkku school management aavashyappadunna permission letterukal nirbandhamaanu. Kuttikal deckil ullappol eppozhum shraddha venam. Ningalude adutha PTA trip eppozhaanu?')

duo('scd064', 'ncc_nss', 'A', 'jetty', 'എൻസിസി ട്രിപ്പിന്\nഇത് അറിയാമോ?', [('A', 'wide', 'അജ്മലേ, കയറുന്ന സ്ഥലവും സമയവും എങ്ങനെ ഉറപ്പാക്കും?'), ('V', 'V', 'ഫാത്തിമാ, ബോർഡിങ് പോയിന്റും സമയവും വാട്സാപ്പിൽ ചോദിക്കണം.'), ('A', 'A', 'ഓരോ ദിവസവും സീസണും അനുസരിച്ച് ഇതിൽ മാറ്റങ്ങൾ വരാം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും മുൻകൂട്ടി എഴുതി ചോദിക്കുക.')],
 'സമയവും സ്ഥലവും\nഎഴുതി ചോദിച്ചു വാങ്ങൂ', topics.CTAS['school'][0], theme='faq',
 cap_ml='എൻസിസി അല്ലെങ്കിൽ എൻഎസ്എസ് ക്യാമ്പ് ട്രിപ്പുകളിൽ ബോർഡിങ് സ്ഥലവും സമയവും കൃത്യമായി മനസ്സിലാക്കുക. ഇവ ഓരോ ദിവസവും സീസൺ അനുസരിച്ചും മാറാം. നിങ്ങൾ ബോട്ട് യാത്ര പ്ലാൻ ചെയ്യുന്നുണ്ടോ?',
 cap_en='Confirm boarding location and timings clearly for NCC or NSS camp trips. These vary by day and season. Are you planning a boat trip soon?',
 cap_mg='NCC allenkil NSS camp tripsil boarding sthalavum samayavum krithyamaayi manassilaakkuka. Iva oro divasavum season anusarichum maaraam. Ningal boat yaathra plan cheyyunnundo?')

duo('sct065', 'school_teacher', 'B', 'canal', '3 കാര്യം:\nസ്കൂൾ ട്രിപ്പിന് ഇത് വേണം', [('A', 'wide', 'സുനിലേ, സ്കൂൾ ബോട്ട് ട്രിപ്പിൽ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'പ്രിയേ, ഒന്നാമതായി, കുട്ടികളുടെ എണ്ണവും വയസ്സും കൃത്യമായി പറയുക.'), ('A', 'A', 'രണ്ടാമതായി, ഡെക്കിൽ കുട്ടികളെ എപ്പോഴും ശ്രദ്ധിക്കുക.'), ('V', 'wide', 'മൂന്നാമതായി, വിവരങ്ങൾ വാട്സാപ്പിൽ വാങ്ങുക.')],
 'സുരക്ഷിത യാത്രയ്ക്ക്\nഇവ ഓർമ്മിക്കൂ', topics.CTAS['school'][0], theme='tip',
 cap_ml='സ്കൂൾ കുട്ടികളുമായുള്ള ബോട്ട് യാത്രയിൽ ഈ 3 കാര്യങ്ങൾ ഓർക്കുക. കൃത്യമായ എണ്ണവും വയസ്സും നൽകുക, ഡെക്കിലെ സുരക്ഷ നോക്കുക, വിവരങ്ങൾ വാട്സാപ്പിൽ വാങ്ങുക. നിങ്ങളുടെ സ്കൂൾ ട്രിപ്പ് പ്ലാൻ ചെയ്തോ?',
 cap_en='Remember these 3 things for school boat trips: provide exact student count and ages, supervise on deck, and get details on WhatsApp. Planned your school trip?',
 cap_mg='School kuttikalumaayulla boat yaathrayil ee 3 kaaryangal orkkuka. Krithyamaaya ennavum vayassum nalkuka, deckile suraksha nokkuka, vivarangal WhatsAppil vaanguka. Ningalude school trip plan cheytho?')

