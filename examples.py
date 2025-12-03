# Приклади текстів для тестування

EXAMPLE_1_NEWS = """
Climate change is accelerating at an unprecedented rate, according to a new report 
released by the United Nations Intergovernmental Panel on Climate Change. The report, 
which synthesizes findings from over 14,000 scientific studies, warns that global 
temperatures could rise by 1.5 degrees Celsius above pre-industrial levels within 
the next two decades. Scientists emphasize that immediate and drastic reductions 
in greenhouse gas emissions are necessary to avoid the most catastrophic consequences. 
The report highlights increased frequency of extreme weather events, rising sea levels, 
and threats to biodiversity as key concerns requiring urgent action from world leaders.
"""

EXAMPLE_2_TECH = """
Artificial intelligence and machine learning are revolutionizing industries across 
the globe. From healthcare diagnostics to autonomous vehicles, AI systems are becoming 
increasingly sophisticated and capable. Recent breakthroughs in natural language 
processing have enabled machines to understand and generate human-like text with 
remarkable accuracy. Companies are investing billions of dollars into AI research 
and development, recognizing its potential to transform business operations and 
create new opportunities. However, experts also raise concerns about ethical 
implications, job displacement, and the need for robust regulatory frameworks 
to ensure responsible AI development and deployment.
"""

EXAMPLE_3_HEALTH = """
Regular physical exercise provides numerous health benefits that extend far beyond 
weight management. Studies consistently show that people who engage in moderate to 
vigorous physical activity for at least 150 minutes per week experience lower rates 
of cardiovascular disease, diabetes, and certain cancers. Exercise also plays a 
crucial role in mental health, reducing symptoms of depression and anxiety while 
improving cognitive function and sleep quality. Additionally, maintaining an active 
lifestyle strengthens bones and muscles, enhances balance and flexibility, and 
contributes to increased longevity and overall quality of life. Health professionals 
recommend incorporating a variety of activities, including aerobic exercise, strength 
training, and flexibility work, into weekly routines.
"""

EXAMPLE_4_BUSINESS = """
The global e-commerce market has experienced explosive growth over the past decade, 
fundamentally changing how consumers shop and businesses operate. Online retail sales 
are projected to exceed 6 trillion dollars by 2024, driven by increased internet 
penetration, smartphone adoption, and evolving consumer preferences for convenience 
and variety. The COVID-19 pandemic accelerated this digital transformation, forcing 
traditional retailers to rapidly develop online presence and omnichannel strategies. 
Major players like Amazon, Alibaba, and emerging startups continue to innovate with 
technologies such as AI-powered recommendations, augmented reality try-ons, and 
same-day delivery services. However, challenges remain, including cybersecurity 
concerns, logistics complexities, and the need to balance online growth with 
sustainable business practices.
"""

# Словник для легкого доступу
EXAMPLES = {
    "1": ("Climate Change Report", EXAMPLE_1_NEWS),
    "2": ("AI Revolution", EXAMPLE_2_TECH),
    "3": ("Health Benefits of Exercise", EXAMPLE_3_HEALTH),
    "4": ("E-commerce Growth", EXAMPLE_4_BUSINESS)
}

def show_examples():
    """Показує доступні приклади"""
    print("\nДоступні приклади:")
    for key, (title, text) in EXAMPLES.items():
        print(f"{key}. {title} ({len(text)} символів)")
    
def get_example(choice):
    """Повертає обраний приклад"""
    if choice in EXAMPLES:
        return EXAMPLES[choice][1]
    return None