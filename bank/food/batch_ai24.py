# food: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fdd118', 'veg_family', 'B', 'houseboat', 'വെജ് ഫാമിലി യാത്രയിൽ\nഭക്ഷണം മാറുമോ?', [('A', 'wide', 'ബൈജൂ, വെജ് ആണെന്ന് പറഞ്ഞിട്ടും നോൺ വെജ് വന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, അത് എങ്ങനെ ശരിയാകും?'), ('A', 'A', 'മെനു ഏതെന്ന് വാട്സാപ്പിൽ ചോദിച്ചു വാങ്ങണം.'), ('V', 'wide', 'എഴുതി വാങ്ങിയാൽ തർക്കം ഒഴിവാക്കാം.')],
 'മെനു മുൻകൂട്ടി ചോദിക്കൂ\nവിഷമം ഒഴിവാക്കൂ', topics.CTAS['food'][0], theme='crm',
 cap_ml='വെജ് ഫാമിലി യാത്രികർ മെനു മുൻകൂട്ടി ചോദിക്കണം. വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് നല്ലതാണ്. നിങ്ങളുടെ വെജ് കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Veg family travelers should ask for the menu in advance. Getting it in writing on WhatsApp is good. Send this to your veg friends.',
 cap_mg='Veg family yathrikar menu munkooti chodikkanam. WhatsAppil ezhuthi vangunnathu nallathanu. Ningalude veg kuttukarkku ithu ayachu kodukkoo.')

duo('fdd120', 'special_diet', 'B', 'homestay', 'അലർജിയുള്ളവർ ബോട്ടിൽ\nശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെ?', [('A', 'wide', 'ജോമോനേ, ഭക്ഷണ അലർജിയുള്ളവർക്ക് വലിയ ബുദ്ധിമുട്ടാണിത്.'), ('V', 'V', 'ടീനേ, ഇതിന് എന്താണ് പരിഹാരം?'), ('A', 'A', 'അലർജി കാര്യം മുൻകൂട്ടി സംസാരിക്കണം.'), ('V', 'wide', 'വാട്സാപ്പിൽ എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'അലർജി വിവരം\nഎഴുതി വാങ്ങുക', topics.CTAS['food'][0], theme='crm',
 cap_ml='ഭക്ഷണ അലർജിയുള്ളവർ യാത്രയ്ക്ക് മുൻപ് അത് പറയണം. വാട്സാപ്പിൽ എഴുതി വാങ്ങുന്നത് സുരക്ഷിതമാണ്. അലർജിയുള്ള സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Those with food allergies should state it before the trip. Getting it in writing on WhatsApp is safe. Send this to friends with allergies.',
 cap_mg='Bhojana allergyyullavar yathraykku munpu athu parayanam. WhatsAppil ezhuthi vangunnathu surakshithamanu. Allergyyulla suhruthukkalkku ithu ayachu kodukkoo.')
