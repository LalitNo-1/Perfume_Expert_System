from experta import *

# -------------------------------
# Fact Classes
# -------------------------------
class UserPreference(Fact):
    """Stores user's perfume preferences"""
    pass


# -------------------------------
# Perfume Expert System
# -------------------------------
class PerfumeExpertSystem(KnowledgeEngine):
    def __init__(self):
        super().__init__()
        self.recommendations = []

    @DefFacts()
    def initial(self):
        yield Fact(action="start")

    # ----------- SUMMER DAILY -----------
    @Rule(Fact(action="recommend"), UserPreference(season="summer"), UserPreference(occasion="daily"))
    def summer_perfumes(self):
        perfumes = [
            {"name": "Parfums de Marly Greenley", "tier": "Luxury", "family": "Fresh Fruity Green",
             "notes": "Green apple, bergamot, cedar, oakmoss, musk",
             "reason": "Juicy, crisp green scent — perfect for hot weather."},
            {"name": "Bvlgari Tygar", "tier": "Luxury", "family": "Citrus Woody",
             "notes": "Grapefruit, ambroxan, musk",
             "reason": "Bright citrus and clean woody tone — great for summer."},
            {"name": "Jean Paul Gaultier Le Beau Le Parfum", "tier": "Mid-range", "family": "Amber Woody",
             "notes": "Pineapple, coconut, tonka bean",
             "reason": "Tropical, sweet, and masculine — fits sunny days."},
            {"name": "Goldfield & Banks Ingenious Ginger", "tier": "Mid-range", "family": "Citrus Aromatic",
             "notes": "Ginger, bergamot, jasmine, amber",
             "reason": "Unique zesty scent — fresh and uplifting."},
            {"name": "Rue Broca Theoremme", "tier": "Affordable", "family": "Fresh Aromatic",
             "notes": "Citrus, lavender, herbs, woods",
             "reason": "Budget-friendly, clean, and refreshing."},
            {"name": "Rasasi Hawas Ice", "tier": "Affordable", "family": "Aquatic Fresh",
             "notes": "Apple, lemon, cardamom, ambergris",
             "reason": "Energetic and light — ideal for daily summer wear."}
        ]
        self.recommendations.extend(perfumes)
        print("✓ Summer / Daily perfumes added")

    # ----------- SUMMER EVENING -----------
    @Rule(Fact(action="recommend"), UserPreference(season="summer"), UserPreference(occasion="evening"))
    def summer_evening_perfumes(self):
        perfumes = [
            {"name": "Louis Vuitton Symphony", "tier": "Luxury", "family": "Citrus Aromatic",
             "notes": "Grapefruit, bergamot, ginger, musk",
             "reason": "Vibrant, elegant, and modern — perfect for summer evenings."},
            {"name": "Bvlgari Tygar", "tier": "Luxury", "family": "Citrus Woody",
             "notes": "Grapefruit, ambroxan, musk",
             "reason": "Bright yet sophisticated — excellent for warm nights."},
            {"name": "Acqua di Gio Profondo", "tier": "Mid-range", "family": "Aromatic Aquatic",
             "notes": "Marine notes, lavender, cypress, musk",
             "reason": "Deep, fresh, and sensual — suits warm evening air."},
            {"name": "Rasasi Black", "tier": "Affordable", "family": "Woody Spicy",
             "notes": "Lavender, cardamom, patchouli, musk",
             "reason": "Mature, versatile, and budget-friendly."},
            {"name": "Afnan Turathi Blue", "tier": "Affordable", "family": "Fresh Woody",
             "notes": "Citrus, amber, woods, musk",
             "reason": "Fresh yet masculine — great for summer nights."}
        ]
        self.recommendations.extend(perfumes)
        print("✓ Summer / Evening perfumes added")

    # ----------- WINTER DAILY -----------
    @Rule(Fact(action="recommend"), UserPreference(season="winter"), UserPreference(occasion="daily"))
    def winter_daily_perfumes(self):
        perfumes = [
            {"name": "Parfums de Marly Greenley", "tier": "Luxury", "family": "Fresh Fruity Green",
             "notes": "Green apple, bergamot, cedar, oakmoss, musk",
             "reason": "Bright and versatile — surprisingly crisp for winter."},
            {"name": "Nishane Hacivat", "tier": "Luxury", "family": "Chypre Fruity Woody",
             "notes": "Pineapple, grapefruit, oakmoss, woods",
             "reason": "Sharp, elegant, and uplifting — perfect for cold mornings."},
            {"name": "YSL Y Le Parfum", "tier": "Mid-range", "family": "Aromatic Amber",
             "notes": "Apple, sage, patchouli, tonka bean",
             "reason": "Warm freshness — refined daily winter scent."},
            {"name": "Diptyque Tam Dao", "tier": "Mid-range", "family": "Woody Aromatic",
             "notes": "Sandalwood, cedar, cypress, musk",
             "reason": "Calming, woody, and balanced — ideal for everyday wear."},
            {"name": "French Avenue Vulcan Feu", "tier": "Affordable", "family": "Woody Spicy",
             "notes": "Cedar, amber, vanilla, pepper",
             "reason": "Affordable, warm, and elegant winter scent."},
            {"name": "Afnan Turathi Blue", "tier": "Affordable", "family": "Fresh Woody",
             "notes": "Citrus, amber, woods, musk",
             "reason": "Bright and energetic — a fresh take on winter style."}
        ]
        self.recommendations.extend(perfumes)
        print("✓ Winter / Daily perfumes added")

    # ----------- WINTER EVENING -----------
    @Rule(Fact(action="recommend"), UserPreference(season="winter"), UserPreference(occasion="evening"))
    def winter_perfumes(self):
        perfumes = [
            {"name": "Tom Ford Tobacco Vanille", "tier": "Luxury", "family": "Oriental Spicy Gourmand",
             "notes": "Tobacco, vanilla, cacao, spices, woods",
             "reason": "Rich and classy — perfect for cold nights."},
            {"name": "Parfums de Marly Layton Exclusif", "tier": "Luxury", "family": "Amber Woody",
             "notes": "Bergamot, apple, cinnamon, oud, vanilla",
             "reason": "Warm, sweet, and luxurious."},
            {"name": "Jean Paul Gaultier Le Male Elixir", "tier": "Mid-range", "family": "Amber Fougere",
             "notes": "Lavender, vanilla, honey, tonka bean",
             "reason": "Deep and seductive winter scent."},
            {"name": "Jean Paul Gaultier Le Male Le Parfum", "tier": "Mid-range", "family": "Amber Oriental",
             "notes": "Cardamom, lavender, vanilla, amber",
             "reason": "Elegant, warm and long-lasting."},
            {"name": "Afnan 9PM", "tier": "Affordable", "family": "Amber Vanilla",
             "notes": "Apple, cinnamon, orange blossom, vanilla",
             "reason": "Sweet, fun, and affordable."},
            {"name": "MenWorks Ambre Leather", "tier": "Affordable", "family": "Leather Amber",
             "notes": "Cardamom, leather, amber, patchouli",
             "reason": "Strong and masculine leather scent."}
        ]
        self.recommendations.extend(perfumes)
        print("✓ Winter / Evening perfumes added")

    # ----------- OFFICE WEAR (GENERAL) -----------
    @Rule(Fact(action="recommend"), UserPreference(occasion="office"))
    def office_perfumes(self):
        perfumes = [
            {"name": "Office for Men by Fragrance One", "tier": "Luxury", "family": "Woody Aromatic",
             "notes": "Bergamot, ambroxan, patchouli, vetiver",
             "reason": "Made for office wear — clean and professional."},
            {"name": "Louis Vuitton Imagination", "tier": "Luxury", "family": "Citrus Aromatic",
             "notes": "Citrus, neroli, black tea, ambroxan, musk",
             "reason": "Elegant and airy — perfect for refined office presence."},
            {"name": "Bleu de Chanel EDP", "tier": "Mid-range", "family": "Woody Aromatic",
             "notes": "Citrus, incense, sandalwood, cedar",
             "reason": "Timeless and smooth — office to evening."},
            {"name": "YSL MYSELF", "tier": "Mid-range", "family": "Aromatic Woody",
             "notes": "Bergamot, orange blossom, patchouli, ambroxan",
             "reason": "Modern and versatile office scent."},
            {"name": "Afnan Supremacy Collector’s Edition", "tier": "Affordable", "family": "Woody Amber",
             "notes": "Apple, patchouli, amber, woods",
             "reason": "Budget-friendly and premium smelling."},
            {"name": "Khadlaj Island", "tier": "Affordable", "family": "Fresh Woody",
             "notes": "Citrus, vetiver, musk, woods",
             "reason": "Clean, subtle, and refreshing — daily office scent."}
        ]
        self.recommendations.extend(perfumes)
        print("✓ Office perfumes added")

    # ----------- PARTY / DATE / WEDDING -----------
    @Rule(Fact(action="recommend"), UserPreference(occasion=L("party") | L("date") | L("wedding")))
    def party_perfumes(self):
        perfumes = [
            {"name": "Dior Sauvage Elixir", "tier": "Luxury", "family": "Aromatic Spicy",
             "notes": "Cinnamon, nutmeg, lavender, amber",
             "reason": "Loud, bold and long lasting — perfect for night outs."},
            {"name": "Parfums de Marly Oajan", "tier": "Luxury", "family": "Oriental Spicy Gourmand",
             "notes": "Cinnamon, honey, amber, vanilla",
             "reason": "Rich and sexy — great for parties."},
            {"name": "Viktor & Rolf Spicebomb Extreme", "tier": "Mid-range", "family": "Oriental Spicy",
             "notes": "Pepper, tobacco, vanilla, tonka bean",
             "reason": "Sweet, smoky and attractive."},
            {"name": "Azzaro The Most Wanted", "tier": "Mid-range", "family": "Amber Spicy",
             "notes": "Cardamom, toffee, vetiver",
             "reason": "Sweet yet masculine — compliment magnet."},
            {"name": "Rasasi Hawas Elixir", "tier": "Affordable", "family": "Amber Fruity",
             "notes": "Apple, cinnamon, amber, musk",
             "reason": "Smells high-end at low price."},
            {"name": "Lattafa Khamrah Qahwa", "tier": "Affordable", "family": "Gourmand Spicy",
             "notes": "Coffee, cinnamon, vanilla, tonka bean",
             "reason": "Warm coffee vibe — perfect for evenings."}
        ]
        self.recommendations.extend(perfumes)
        print("✓ Party / Date / Wedding perfumes added")

    # ----------- SPORTY WEAR -----------
    @Rule(Fact(action="recommend"), UserPreference(occasion="sport"))
    def sport_perfumes(self):
        perfumes = [
            {"name": "Louis Vuitton Pacific Chill", "tier": "Luxury", "family": "Citrus Aromatic",
             "notes": "Blackcurrant, mint, citron, basil",
             "reason": "Super fresh and energizing — post-gym freshness."},
            {"name": "Louis Vuitton Afternoon Swim", "tier": "Luxury", "family": "Citrus Aquatic",
             "notes": "Orange, bergamot, mandarin",
             "reason": "Crisp and refreshing — active day scent."},
            {"name": "Paco Rabanne Invictus", "tier": "Mid-range", "family": "Fresh Aquatic Woody",
             "notes": "Grapefruit, marine accord, ambergris",
             "reason": "Sporty and youthful vibe."},
            {"name": "Bleu de Chanel EDT", "tier": "Mid-range", "family": "Woody Aromatic",
             "notes": "Citrus, incense, cedar",
             "reason": "Classy and versatile — gym to outing."},
            {"name": "MenWorks Atlantic Chill", "tier": "Affordable", "family": "Aquatic Fresh",
             "notes": "Sea breeze, citrus, amber",
             "reason": "Clean, light and budget-friendly."},
            {"name": "Rue Broca Theoremme", "tier": "Affordable", "family": "Fresh Aromatic",
             "notes": "Citrus, lavender, woods",
             "reason": "Simple, fresh, perfect after sports."}
        ]
        self.recommendations.extend(perfumes)
        print("✓ Sport perfumes added")

    # ----------- SIGNATURE SCENTS -----------
    @Rule(Fact(action="recommend"), UserPreference(occasion="signature"))
    def signature_perfumes(self):
        perfumes = [
            {"name": "Creed Aventus", "tier": "Luxury", "family": "Fruity Chypre",
             "notes": "Pineapple, birch, oakmoss, musk",
             "reason": "Timeless masculine signature — classy and confident."},
            {"name": "Neesh Signature Scent", "tier": "Luxury", "family": "Amber Woody",
             "notes": "Spices, woods, amber, musk",
             "reason": "Refined and versatile — all day signature."},
            {"name": "Versace Eros EDP", "tier": "Mid-range", "family": "Aromatic Vanilla Woody",
             "notes": "Mint, apple, tonka bean, vanilla"},
            {"name": "Carolina Herrera Bad Boy Cobalt", "tier": "Mid-range", "family": "Aromatic Fougere",
             "notes": "Lavender, truffle, vetiver, cedarwood"},
            {"name": "Scentedelic Dopamine Absolu 2.0", "tier": "Affordable", "family": "Amber Fresh",
             "notes": "Citrus, tonka bean, vanilla, woods"},
            {"name": "Rasasi Hawas", "tier": "Affordable", "family": "Fruity Fresh Amber",
             "notes": "Apple, cardamom, ambergris, musk"}
        ]
        self.recommendations.extend(perfumes)
        print("✓ Signature perfumes added")

    # ----------- DISPLAY RESULTS -----------
    @Rule(Fact(action="display_results"), salience=-1)
    def show_results(self):
        print("\n" + "="*80)
        print("MEN'S PERFUME RECOMMENDATIONS")
        print("="*80)
        for i, p in enumerate(self.recommendations, 1):
            print(f"\n{i}. {p['name']} ({p['tier']})")
            print(f"   Family: {p['family']}")
            print(f"   Notes: {p['notes']}")
            print(f"   Why: {p.get('reason', 'No reason provided.')}")
        print("\nTotal:", len(self.recommendations))
        print("="*80)


# -------------------------------
# Input & Run Functions
# -------------------------------
def get_user_input():
    prefs = {}
    season = input("\n1. Season (summer/winter): ").strip().lower()
    if season in ["summer", "winter"]:
        prefs["season"] = season

    occasion = input("2. Occasion (daily/office/evening/party/date/wedding/sport/signature): ").strip().lower()
    if occasion:
        prefs["occasion"] = occasion

    return prefs


def run_expert_system(prefs):
    engine = PerfumeExpertSystem()
    engine.reset()
    for k, v in prefs.items():
        engine.declare(UserPreference(**{k: v}))
    engine.declare(Fact(action="recommend"))
    engine.run()
    engine.declare(Fact(action="display_results"))
    engine.run()


# -------------------------------
# Main Loop
# -------------------------------
def main():
    print("\n" + "="*80)
    print("WELCOME TO THE MEN'S PERFUME EXPERT SYSTEM")
    print("="*80)

    while True:
        prefs = get_user_input()
        if not prefs:
            print("No valid input provided. Please try again.")
            continue
        run_expert_system(prefs)

        again = input("\nWould you like another recommendation? (yes/no): ").strip().lower()
        if again not in ["yes", "y"]:
            print("\nThanks for using the Perfume Expert System! Goodbye 👋")
            break


if __name__ == "__main__":
    main()
#source VenvPerfume/bin/activate
#python PerfumeGuide.py
