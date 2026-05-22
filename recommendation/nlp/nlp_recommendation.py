import random

def generate_recommendation(skin_type, problems):
    base_intro = [
        "After carefully analyzing your skin,",
        "Based on your current skin condition,",
        "Upon evaluating your skin image, it appears that",
        "From the analysis of your facial skin,"
    ]

    skin_type_tips = {
        "oily": (
            "your skin tends to produce excess oil, which can clog pores easily. "
            "Using lightweight, oil-free, and non-comedogenic products can help maintain balance. "
            "Gentle foaming cleansers are recommended to remove excess oil without over-drying."
        ),
        "dry": (
            "your skin appears dehydrated and slightly sensitive. "
            "Focus on hydration by using gentle, creamy cleansers and rich moisturizers. "
            "Avoid frequent washing and harsh products that can further damage the skin barrier."
        ),
        "normal": (
            "your skin appears well-balanced. "
            "Maintaining a consistent routine with mild cleansing, moisturization, and sun protection "
            "will help preserve your skin's natural health."
        )
    }

    # FIXED: Exact match for model classes (lowercase versions)
    # Model outputs: Darkcircle, Acne_marks, Blackheads, Solar_lentigo, Perioral_hyperpigmentation, Acne_vulgaris, Acne, Melasma
    problem_tips = {
        "darkcircle": [
            (
                "Dark circles can result from genetics, lack of sleep, dehydration, or thin under-eye skin. "
                "Adequate rest and hydration are essential for improvement."
            ),
            (
                "Using gentle eye creams and avoiding rubbing the under-eye area may help reduce discoloration "
                "and puffiness over time."
            ),
            (
                "Managing stress and maintaining a healthy lifestyle can also positively affect under-eye appearance."
            )
        ],

        "acne_marks": [
            (
                "Post-inflammatory hyperpigmentation occurs after acne heals, leaving dark marks. "
                "These marks usually fade gradually with proper care and sun protection."
            ),
            (
                "Gentle exfoliation and skin-soothing products can help improve skin texture "
                "and support natural fading of marks without irritating the skin."
            ),
            (
                "Avoid picking at acne, as it increases the risk of long-lasting marks and uneven tone."
            )
        ],

        "blackheads": [
            (
                "Blackheads are open pores filled with oil and debris that oxidize when exposed to air. "
                "They are commonly seen on oily or combination skin types."
            ),
            (
                "Regular gentle cleansing and mild exfoliation can help reduce blackhead formation. "
                "Avoid aggressive scrubbing, which may irritate the skin."
            ),
            (
                "Using lightweight, non-comedogenic products can help keep pores clear "
                "and reduce the recurrence of blackheads."
            )
        ],

        "solar_lentigo": [
            (
                "Solar lentigines are sun-induced dark spots that develop over time. "
                "Protecting the skin from UV exposure is the most important preventive measure."
            ),
            (
                "Antioxidant-based skincare may help improve overall skin tone. "
                "For more noticeable improvement, professional dermatological treatments can be considered."
            ),
            (
                "Regular sunscreen use can prevent these spots from becoming darker or more prominent."
            )
        ],

        "perioral_hyperpigmentation": [
            (
                "Perioral hyperpigmentation refers to dark discoloration around the mouth area, "
                "often influenced by sun exposure, hormonal changes, or repeated irritation."
            ),
            (
                "This area is sensitive, so avoiding harsh products and excessive rubbing is important. "
                "Consistent sunscreen application can help prevent further darkening."
            ),
            (
                "Gradual improvement may be seen with gentle brightening ingredients and proper skin care, "
                "but results usually take time."
            )
        ],

        "acne_vulgaris": [
            (
                "Acne is commonly associated with clogged pores, excess oil, and inflammation. "
                "Cleansing twice daily and avoiding touching or picking the skin can help reduce breakouts. "
                "Consistency in skincare is important, as visible improvement may take several weeks."
            ),
            (
                "Managing acne involves controlling oil production while keeping the skin hydrated. "
                "Using non-comedogenic products and avoiding heavy cosmetics can support healing "
                "and prevent future breakouts."
            ),
            (
                "Lifestyle factors such as stress, diet, and sleep can also influence acne. "
                "Maintaining a healthy routine alongside gentle skincare may improve results over time."
            )
        ],

        "acne": [
            (
                "Active acne requires consistent care and patience. "
                "Maintain a gentle cleansing routine twice daily to reduce oil and prevent clogged pores."
            ),
            (
                "Avoid touching, picking, or squeezing acne-prone areas, as this can lead to scarring "
                "and worsen inflammation."
            ),
            (
                "Consider using non-comedogenic, oil-free products specifically designed for acne-prone skin. "
                "Results typically take 6-8 weeks of consistent care."
            )
        ],

        "melasma": [
            (
                "Melasma is a pigmentation condition often linked to sun exposure and hormonal changes. "
                "Daily use of broad-spectrum sunscreen is essential to prevent darkening of existing patches."
            ),
            (
                "Brightening ingredients like vitamin C or niacinamide may gradually improve uneven tone. "
                "Harsh exfoliation should be avoided, as it can worsen pigmentation."
            ),
            (
                "Long-term management of melasma requires sun protection and patience, "
                "as pigmentation typically fades slowly over time."
            )
        ]
    }

    intro = random.choice(base_intro)
    skin_text = skin_type_tips.get(skin_type.lower() if skin_type else "normal", "")

    problem_recommendations = []
    for problem in problems:
        # Normalize to lowercase for matching
        normalized_problem = problem.lower().strip()
        
        tips = problem_tips.get(normalized_problem)
        if tips:
            problem_recommendations.append(f"- {random.choice(tips)}")
        else:
            print(f"⚠️ No tips found for problem: '{problem}' (normalized: '{normalized_problem}')")

    if not problem_recommendations:
        return f"{intro} {skin_text}\n\nNo significant skin conditions were detected. Maintain a healthy skincare routine."

    recommendation = (
        f"{intro} {skin_text}\n\n"
        "Based on the detected skin conditions:\n"
        + "\n".join(problem_recommendations)
    )

    return recommendation


# MAIN FUNCTION USED BY APP
def get_recommendation_from_ai(skin_type, detected_problems):
    """
    Main entry point for generating recommendations.
    
    Args:
        skin_type (str): The classified skin type (oily, dry, normal)
        detected_problems (list): List of detected skin problems
    
    Returns:
        str: Generated recommendation text
    """
    return generate_recommendation(skin_type, detected_problems)