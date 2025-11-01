from utils import fetch_profile_image

def analyze_username(username):
    signals = {}
    
    # 1. Profile image
    img = fetch_profile_image(username)
    signals['image_found'] = 1 if img else 0
    
    # 2. Username pattern (example: similarity to target username)
    # Here we can add more features: stylometry, network overlap, bio keywords
    signals['username_similarity'] = 0.7  # dummy score
    
    # 3. Weighted scoring
    # assign weights: image 0.6, username 0.4
    score = signals['image_found']*0.6 + signals['username_similarity']*0.4
    signals['confidence'] = round(score*100, 2)
    
    return signals

if __name__ == "__main__":
    user = input("Enter Instagram username: ")
    result = analyze_username(user)
    print(f"Analysis for {user}:")
    print(result)
