# family: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fmd105', 'joint_family', 'A', 'houseboat', 'വലിയ കുടുംബ യാത്രയ്ക്ക്\nഒരു ബോട്ട് മതിയോ?', [('A', 'wide', 'ബൈജൂ, എല്ലാവർക്കും ഒരേ ബോട്ടിൽ പോകാൻ പറ്റുമോ'), ('V', 'V', 'ലക്ഷ്മീ, റൂമുകളും സൗകര്യങ്ങളും തികയുമോ'), ('A', 'A', 'ബോട്ടിലെ അംഗങ്ങളുടെ പരിമിതി ചോദിക്കൂ'), ('V', 'wide', 'വിവരങ്ങൾ വാട്സാപ്പിൽ വാങ്ങുക')],
 'കുടുംബത്തോടൊപ്പം\nഒരുമിച്ച് യാത്ര ചെയ്യൂ', topics.CTAS['family'][0], theme='new',
 cap_ml='വലിയ കുടുംബത്തോടൊപ്പം ബോട്ട് യാത്ര ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? അംഗങ്ങളുടെ എണ്ണവും റൂമുകളുടെ കാര്യവും മുൻകൂട്ടി ചോദിച്ചറിയുക. നിങ്ങളുടെ കുടുംബത്തിനായി ഈ വിവരം ഷെയർ ചെയ്യൂ.',
 cap_en='What are the things to keep in mind when traveling with a large family? Check the guest limits and rooms in advance. Share this info with your family.',
 cap_mg='Valiya kudumbathodoppam boat yatra cheyumbol shraddhikenda karyangal enthenkeyanu. Angangalude ennavum roomുകളുടെ karyavum munkutti chodichariyuka. Ningalude kudumbathinayi ee vivaram share cheyoo.')

duo('fmd107', 'elders_trip', 'A', 'veranda', 'പ്രായമായവർക്ക് ബോട്ടിൽ\nബാത്ത്റൂം എളുപ്പമാണോ?', [('A', 'wide', 'ബാലാ, മുതിർന്നവർക്ക് നടക്കാൻ പ്രയാസമുണ്ടാകാം'), ('V', 'V', 'ശാന്തേ, റൂമിനോട് അടുത്താണോ ബാത്ത്റൂം'), ('A', 'A', 'ബോട്ടിലെ സൗകര്യങ്ങൾ ചോദിച്ചറിയുക'), ('V', 'wide', 'വാട്സാപ്പിൽ വിവരങ്ങൾ വാങ്ങുക')],
 'മുതിർന്നവരുടെ\nസൗകര്യം നോക്കൂ', topics.CTAS['family'][0], theme='faq',
 cap_ml='പ്രായമായവർക്ക് ബോട്ട് യാത്രയിൽ ബാത്ത്റൂം സൗകര്യം എങ്ങനെയാണെന്ന് ചോദിച്ചറിയണം. മുതിർന്നവരുടെ ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കാൻ മുൻകൂട്ടി സംസാരിക്കുക. മുതിർന്നവർക്കൊപ്പം യാത്ര ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?',
 cap_en='Check the bathroom accessibility for elders during the boat trip. Talk in advance to avoid difficulties for seniors. What should you look out for when traveling with elders?',
 cap_mg='Prayamayavarku boat yatrayil bathroom soukaryam enganeyennu chodichariyanam. Muthirnavarude budhimuttukal ozhivakkan munkutti samsarikuka. Muthirnavarkkoppam yatra cheyumbol enthenkilum shraddhikanamoo?')

