from django.core.management.base import BaseCommand

from apps.contact.models import ContactMessage
from apps.core.models import FAQ, Recommendation, SiteSetting
from apps.diseases.models import Disease, DiseaseCategory
from apps.pharmacies.models import Pharmacy, PharmacyInventory
from apps.products.models import DosageGuide, Product


class Command(BaseCommand):
    help = "Populate the platform with demo content."

    def handle(self, *args, **options):
        product, _ = Product.objects.update_or_create(
            slug="yongoq-bargi-antiseptigi",
            defaults={
                "name": "Yongʻoq bargi antiseptik eritmasi",
                "short_description": (
                    "Yongʻoq bargi ekstrakti asosidagi, teri va ogʻiz bo‘shlig‘i uchun "
                    "yordamchi antiseptik vosita haqida axborot platformasi."
                ),
                "full_description": (
                    "Mazkur platforma yongʻoq bargi asosidagi antiseptik vositaning "
                    "imkoniyatlari, ehtiyotkor qo‘llash qoidalari va jamoatchilik uchun "
                    "muhim sog‘liq ma’lumotlarini taqdim etadi."
                ),
                "benefits": (
                    "Yengil antiseptik xususiyatlar, gigiyenani qo‘llab-quvvatlash, "
                    "teri yuzasini tozalash va ayrim holatlarda yordamchi vosita sifatida foydalanish."
                ),
                "composition": (
                    "Yongʻoq bargi ekstrakti, tozalangan suv, yordamchi stabilizator komponentlar."
                ),
                "usage_notes": (
                    "Faqat tashqi qo‘llash yoki mutaxassis tavsiyasi bo‘lsa ogʻiz bo‘shlig‘ini "
                    "chayish uchun suyultirilgan ko‘rinishda ishlatiladi."
                ),
                "precautions": (
                    "Ko‘zga tushirmang, allergik belgi kuzatilsa qo‘llashni to‘xtating, "
                    "bolalarda shifokor maslahatisiz ishlatmang."
                ),
                "storage_conditions": (
                    "Quruq, quyosh nuri tushmaydigan joyda, 25°C dan yuqori bo‘lmagan haroratda saqlang."
                ),
                "is_active": True,
            },
        )

        skin, _ = DiseaseCategory.objects.update_or_create(
            slug="teri-kasalliklari",
            defaults={
                "name": "Teri kasalliklari",
                "description": "Teri bilan bog‘liq holatlar uchun ta’limiy ma’lumotlar va ehtiyotkor tavsiyalar.",
            },
        )
        oral, _ = DiseaseCategory.objects.update_or_create(
            slug="ogiz-boshligi-kasalliklari",
            defaults={
                "name": "Ogʻiz bo‘shlig‘i kasalliklari",
                "description": "Ogʻiz ichki qavati yalligʻlanishlari bo‘yicha umumiy axborot sahifalari.",
            },
        )

        disease_rows = [
            (
                skin,
                "Dermatit",
                "dermatit",
                "Teri qizarishi, qichishish va sezuvchanlik bilan kechuvchi holat.",
                "Qizarish, qichishish, toshma, quruqlik yoki achishish kuzatilishi mumkin.",
                "Teri yuzasini toza saqlashda yordamchi vosita sifatida ehtiyotkor qo‘llanilishi mumkin.",
                "Ochiq yara, kuchli allergiya yoki keng maydonli zararlanishda mustaqil qo‘llash tavsiya etilmaydi.",
                "Belgilar kuchaysa yoki uzoq davom etsa shifokorga murojaat qiling.",
            ),
            (
                skin,
                "Yara va kesilishlar",
                "yara-va-kesilishlar",
                "Maishiy mayda jarohatlar va yuzaki kesilishlar uchun umumiy ma’lumot.",
                "Og‘riq, qonash, teri yaxlitligining buzilishi, ba'zan shish.",
                "Yuzaki teri tozaligini saqlashda yordamchi vosita sifatida qo‘llanilishi mumkin.",
                "Chuqur yara, kuchli qonash yoki yiringlashda faqat shifokor ko‘rigidan keyin qo‘llang.",
                "Jarohat chuqur bo‘lsa yoki infeksiya alomatlari paydo bo‘lsa shifokorga murojaat qiling.",
            ),
            (
                skin,
                "Zamburugʻli kasalliklar",
                "zamburugli-kasalliklar",
                "Teri va tirnoq sohasida uchraydigan zamburugʻli holatlar haqida umumiy ma’lumot.",
                "Qichishish, qipiqlanish, noqulay hid, terining rang o‘zgarishi mumkin.",
                "Gigiyena choralarini qo‘llab-quvvatlovchi yordamchi vosita sifatida foydalanilishi mumkin.",
                "Asosiy zamburugʻga qarshi davolashni almashtirmaydi.",
                "Belgilar yoyilsa yoki takrorlansa, dermatolog ko‘rigiga murojaat qiling.",
            ),
            (
                oral,
                "Stomatit",
                "stomatit",
                "Ogʻiz bo‘shlig‘i shilliq qavatining yalligʻlanishi.",
                "Ogʻriqli yara, qizarish, ovqatlanishda noqulaylik, yonish hissi.",
                "Suyultirilgan eritma bilan ehtiyotkor chayish gigiyenani qo‘llab-quvvatlashi mumkin.",
                "Yutib yubormang, bolalarda yoki homiladorlik davrida mutaxassis maslahati zarur.",
                "5-7 kun ichida o‘tmasa shifokorga murojaat qiling.",
            ),
            (
                oral,
                "Ogʻizdagi yalligʻlanishlar",
                "ogizdagi-yalliglanishlar",
                "Shilliq qavatda yalligʻlanish va noqulaylik bilan bog‘liq turli holatlar.",
                "Shish, qizarish, sezuvchanlik, achishish va ba'zan og‘riq.",
                "Suyultirilgan ko‘rinishda, mutaxassis tavsiyasi bilan, yordamchi chayish vositasi sifatida qo‘llanishi mumkin.",
                "Kuchli og‘riq yoki qonashda o‘zboshimchalik bilan davolanish tavsiya etilmaydi.",
                "Stomatolog yoki terapevt ko‘rigiga murojaat qilish tavsiya etiladi.",
            ),
        ]

        for category, name, slug, short_description, symptoms, supportive_usage, warning_notes, when_to_see_doctor in disease_rows:
            Disease.objects.update_or_create(
                slug=slug,
                defaults={
                    "category": category,
                    "name": name,
                    "short_description": short_description,
                    "symptoms": symptoms,
                    "supportive_usage": supportive_usage,
                    "warning_notes": warning_notes,
                    "when_to_see_doctor": when_to_see_doctor,
                    "is_published": True,
                },
            )

        for guide in [
            {
                "audience_type": "adult",
                "title": "Kattalar uchun umumiy qo‘llash",
                "description": "Teri yuzasiga kuniga 1-2 marta, tozalangan sohaga ehtiyotkor surtish tavsiya etiladi.",
                "frequency": "Kuniga 1-2 marta",
                "notes": "Katta maydonga qo‘llashdan oldin kichik sohada sinab ko‘rish maqsadga muvofiq.",
                "caution": "Shikastlangan chuqur yara bo‘lsa shifokor bilan maslahatlashing.",
            },
            {
                "audience_type": "child",
                "title": "Bolalar uchun ehtiyotkor tavsiya",
                "description": "Faqat pediatr yoki shifokor tavsiyasi bilan, kichik hajmda va nazorat ostida qo‘llang.",
                "frequency": "Mutaxassis tavsiyasiga ko‘ra",
                "notes": "Yutib yuborish xavfi bo‘lgan yosh bolalarda mustaqil qo‘llash tavsiya etilmaydi.",
                "caution": "Allergik reaksiya ehtimoli sababli birinchi qo‘llashda diqqat bilan kuzating.",
            },
        ]:
            DosageGuide.objects.update_or_create(
                title=guide["title"],
                audience_type=guide["audience_type"],
                defaults=guide,
            )

        pharmacy_rows = [
            ("Sogʻlom Hayot", "soglom-hayot", "Toshkent shahri", "Toshkent", "Amir Temur ko‘chasi, 18", "+998 71 200 11 22", True, "24 dona"),
            ("Mehr Dorixona", "mehr-dorixona", "Samarqand viloyati", "Samarqand", "Registon ko‘chasi, 44", "+998 66 235 88 99", True, "12 dona"),
            ("Shifo Plus", "shifo-plus", "Fargʻona viloyati", "Fargʻona", "Alisher Navoiy ko‘chasi, 7", "+998 73 244 55 66", False, ""),
            ("Oila Med Farm", "oila-med-farm", "Buxoro viloyati", "Buxoro", "Istiqlol ko‘chasi, 3", "+998 65 221 10 20", True, "8 dona"),
        ]

        for name, slug, region, city, address, phone, available, quantity in pharmacy_rows:
            pharmacy, _ = Pharmacy.objects.update_or_create(
                slug=slug,
                defaults={
                    "name": name,
                    "region": region,
                    "city": city,
                    "address": address,
                    "phone": phone,
                    "is_active": True,
                },
            )
            PharmacyInventory.objects.update_or_create(
                pharmacy=pharmacy,
                product=product,
                defaults={"is_available": available, "quantity_optional": quantity},
            )

        for title, content, priority in [
            ("Allergiya kuzatilsa darhol to‘xtating", "Terida qizarish yoki qichishish kuchaysa, vositani ishlatishni to‘xtatib, mutaxassisga murojaat qiling.", 1),
            ("Ko‘z va shilliq qavatga tekkizmang", "Ko‘zga tushsa, ko‘p suv bilan yuvish zarur.", 2),
            ("Asosiy davolashni almashtirmaydi", "Yongʻoq bargi antiseptigi to‘liq klinik davolash rejimini almashtirmaydi.", 3),
            ("Bolalarda ehtiyotkorlik bilan foydalaning", "Bolalarda qo‘llashdan oldin pediatr bilan maslahatlashish tavsiya etiladi.", 4),
        ]:
            Recommendation.objects.update_or_create(
                title=title,
                defaults={"content": content, "priority": priority, "is_active": True},
            )

        for question, answer, order in [
            ("Bu vosita dori o‘rnini bosadimi?", "Yo‘q. U yordamchi vosita sifatida baholanadi va asosiy davolashni almashtirmaydi.", 1),
            ("Bolalarda qo‘llash mumkinmi?", "Faqat shifokor yoki pediatr tavsiyasi bilan va ehtiyotkorlik bilan qo‘llash kerak.", 2),
            ("Ogʻiz bo‘shlig‘ida ishlatish mumkinmi?", "Suyultirilgan holatda va mutaxassis tavsiyasi bilan chayish maqsadida foydalanish mumkin.", 3),
            ("Qaerdan topish mumkin?", "Dorixonalarda mavjudlik bo‘limida hudud va shahar bo‘yicha qidirish mumkin.", 4),
        ]:
            FAQ.objects.update_or_create(
                question=question,
                defaults={"answer": answer, "order": order, "is_active": True},
            )

        SiteSetting.objects.update_or_create(
            pk=1,
            defaults={
                "site_name": "Yongʻoq bargidan antiseptik vosita tayyorlash",
                "hero_title": "Yongʻoq bargi asosidagi antiseptik vosita bo‘yicha ishonchli platforma",
                "hero_subtitle": (
                    "Teri va ogʻiz bo‘shlig‘i gigiyenasida yordamchi vosita sifatida qo‘llanilishi mumkin bo‘lgan "
                    "antiseptik yechim haqida vazmin ma’lumotlar."
                ),
                "phone": "+998 71 000 00 00",
                "email": "info@yongoq.uz",
                "address": "Toshkent shahri, Sog‘liqni saqlash axborot markazi",
                "facebook_url": "https://facebook.com/",
                "telegram_url": "https://t.me/",
                "instagram_url": "https://instagram.com/",
                "footer_note": "Platformadagi barcha ma’lumotlar ta’limiy xarakterga ega.",
            },
        )

        if not ContactMessage.objects.exists():
            ContactMessage.objects.create(
                full_name="Dilnoza Karimova",
                phone="+998 90 123 45 67",
                email_optional="dilnoza@example.com",
                subject="Hamkorlik bo‘yicha savol",
                message="Hududiy seminar uchun ma’lumot materiallarini olish imkoniyati bormi?",
            )

        self.stdout.write(self.style.SUCCESS("Demo data seeded successfully."))
