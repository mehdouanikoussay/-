/**
 * Bakery ERP System - Chatbot JavaScript
 * Simple JS-based chatbot with predefined responses
 */

// Predefined responses for the chatbot
const CHATBOT_RESPONSES = {
    // Greetings
    'hi': 'Hello! Welcome to our bakery 🥖 How can I help you today?',
    'hello': 'Hi there! Welcome to our bakery! What can I do for you?',
    'hey': 'Hey! Welcome to our bakery! How may I assist you?',
    'good morning': 'Good morning! Start your day with our fresh baked goods! ☀️',
    'good afternoon': 'Good afternoon! How can I help you today?',
    'good evening': 'Good evening! Looking for a sweet treat? 🌙',
    
    // Hours
    'hours': 'We are open from 6 AM to 8 PM every day. 🕕',
    'open': 'We are open from 6 AM to 8 PM every day, including weekends!',
    'close': 'We close at 8 PM every day.',
    'time': 'Our hours are 6 AM to 8 PM daily.',
    'when': 'We\'re open daily from 6 AM to 8 PM!',
    
    // Products
    'products': 'We have a variety of fresh products: bread, croissants, cakes, pastries, cookies, muffins, and donuts! 🍞🥐🎂',
    'menu': 'Our menu includes: Artisan breads, buttery croissants, custom cakes, fresh pastries, cookies, muffins, and donuts!',
    'food': 'We offer fresh baked goods including bread, pastries, cakes, and more!',
    'items': 'Check out our full catalog for all our delicious items!',
    
    // Specific products
    'bread': 'We offer sourdough, whole wheat, white bread, baguette, and rye bread. All baked fresh daily! 🍞',
    'sourdough': 'Our sourdough bread has a crispy crust and tangy flavor. $6.99 per loaf!',
    'baguette': 'Our French baguettes are crispy on the outside, soft inside. $3.99 each!',
    'croissant': 'Our croissants are buttery and flaky! We have plain, chocolate, and almond croissants. 🥐',
    'cake': 'We have chocolate cake, vanilla cake, cheesecake, and custom birthday cakes! 🎂',
    'birthday cake': 'We make custom birthday cakes! Prices start at $24.99. Order 3 days in advance!',
    'wedding cake': 'We create beautiful wedding cakes! Contact us for consultation and pricing. 💒',
    'pastry': 'Our pastries include danishes, turnovers, and cream puffs. Perfect with coffee! 🥮',
    'cookie': 'We bake chocolate chip, oatmeal raisin, sugar cookies, and macarons daily! 🍪',
    'muffin': 'Try our blueberry, chocolate, or banana nut muffins! $3.49 each 🧁',
    'donut': 'We have glazed, chocolate, and jelly donuts! Fresh every morning 🍩',
    
    // Pricing
    'price': 'Our prices vary by product. Bread starts at $3, croissants at $2.50, cakes from $15. Check our catalog for details!',
    'cost': 'Bread: $3-7, Croissants: $2.50-4, Cakes: $15-30, Cookies: $1.50-3 each',
    'how much': 'Check our online catalog for current prices on all items!',
    'expensive': 'We offer competitive prices for artisan quality! Bread starts at just $3.',
    'cheap': 'We have options for every budget! Check our catalog for details.',
    
    // Orders
    'order': 'You can place an order through our online catalog! Just browse products and add to cart. 🛒',
    'buy': 'Browse our products and add items to your cart to place an order!',
    'purchase': 'Simply browse our catalog, add items to cart, and checkout!',
    'cart': 'Add items to your cart and proceed to checkout when ready!',
    'checkout': 'Review your cart and complete the checkout process to place your order!',
    
    // Delivery
    'delivery': 'We offer delivery within 5 miles for orders over $25. Delivery fee is $5. 🚚',
    'deliver': 'Yes, we deliver! Free delivery for orders over $50, otherwise $5 fee.',
    'shipping': 'Local delivery available within 5 miles. $5 fee or free over $50!',
    'pickup': 'You can also pick up your order at our bakery!',
    
    // Payment
    'payment': 'We accept cash, credit cards, debit cards, and bank transfers. 💳',
    'pay': 'We accept: Cash, Visa, Mastercard, Amex, and bank transfers.',
    'card': 'Yes, we accept all major credit cards!',
    'cash': 'Yes, we accept cash payments!',
    
    // Contact
    'contact': 'You can reach us at (555) 123-4567 or email us at hello@bakeryerp.com 📞',
    'phone': 'Our phone number is (555) 123-4567. Call us for orders! 📞',
    'email': 'You can email us at hello@bakeryerp.com 📧',
    'call': 'Call us at (555) 123-4567 during business hours!',
    
    // Location
    'location': 'We are located at 123 Bakery Street, Sweet Town, ST 12345 📍',
    'address': '123 Bakery Street, Sweet Town, ST 12345',
    'where': 'Find us at 123 Bakery Street in Sweet Town!',
    'find': 'We\'re at 123 Bakery Street. Look for the big bread sign!',
    
    // Dietary
    'vegan': 'We have vegan options! Ask about our vegan bread and pastries. 🌱',
    'vegetarian': 'Most of our products are vegetarian-friendly!',
    'gluten': 'We offer gluten-free bread and cookies. Please ask for availability. 🌾',
    'gluten-free': 'Yes, we have gluten-free options! Check our catalog.',
    'allergy': 'Please inform us of any allergies. We handle nuts, dairy, and gluten in our kitchen. ⚠️',
    'nut': 'We use nuts in some products. Please let us know about any allergies!',
    'dairy': 'Many products contain dairy. Ask about dairy-free options!',
    'sugar': 'We have some sugar-free options available. Ask in store!',
    
    // Custom orders
    'custom': 'Yes, we do custom orders for birthdays, weddings, and special events! 🎉',
    'special': 'We love special orders! Tell us what you need.',
    'personalized': 'We can customize cakes and pastries for your special occasion!',
    'birthday': 'We make custom birthday cakes! Order at least 3 days in advance. 🎂🎈',
    'wedding': 'We create beautiful wedding cakes! Contact us for consultation and pricing. 💒',
    'event': 'We cater for events! Contact us for bulk orders and catering.',
    'catering': 'Yes, we offer catering services! Email us for details.',
    
    // Promotions
    'discount': 'We offer 10% discount on orders over $50! Check our promotions page. 💰',
    'sale': 'Check our website for current promotions and special offers!',
    'promo': 'Sign up for our newsletter to get exclusive deals!',
    'deal': 'Order over $50 and get 10% off!',
    'offer': 'We have weekly specials! Check our catalog.',
    'loyalty': 'Join our loyalty program! Earn points with every purchase. ⭐',
    'points': 'Earn 1 point per $1 spent. 100 points = $5 off!',
    
    // Quality
    'fresh': 'All our products are baked fresh every morning! 🌅',
    'quality': 'We use only the finest ingredients for the best quality!',
    'organic': 'We use organic flour and ingredients whenever possible. 🌿',
    'ingredients': 'We use high-quality, natural ingredients in all our products.',
    
    // Help
    'help': 'I can help you with: products, prices, hours, orders, delivery, and more! Just ask. 😊',
    'support': 'I\'m here to help! What do you need assistance with?',
    'question': 'Feel free to ask anything about our bakery!',
    'assist': 'How can I assist you today?',
    
    // Goodbye
    'bye': 'Thank you for visiting! Have a sweet day! 👋',
    'goodbye': 'Goodbye! Come back soon! 🥖👋',
    'see you': 'See you soon! Enjoy our baked goods!',
    'later': 'See you later! Thanks for chatting!',
    
    // Thanks
    'thanks': 'You\'re welcome! Enjoy our delicious baked goods! 🙏',
    'thank you': 'You\'re very welcome! Is there anything else I can help with?',
    'appreciate': 'Thank you for choosing our bakery!',
    
    // Feedback
    'good': 'Thank you! We\'re glad you enjoyed it! 😊',
    'great': 'Awesome! We love hearing positive feedback!',
    'amazing': 'Wow, thank you so much! You made our day!',
    'delicious': 'We\'re so happy you enjoyed our baked goods!',
    'bad': 'We\'re sorry to hear that. Please contact us so we can make it right.',
    'terrible': 'We apologize for the bad experience. Please let us know how we can improve.',
    'complaint': 'We\'re sorry. Please email us at hello@bakeryerp.com with your concerns.',
    
    // Default
    'default': 'I\'m sorry, I didn\'t understand that. Try asking about: products, hours, prices, or orders. 🤔'
};

// Keywords mapping for better matching
const CHATBOT_KEYWORDS = {
    'hi': ['hi', 'hey', 'hello', 'greetings', 'yo', 'hiya'],
    'hours': ['hours', 'hour', 'open', 'close', 'time', 'when', 'schedule'],
    'products': ['products', 'product', 'menu', 'items', 'food', 'baked', 'goods', 'sell'],
    'bread': ['bread', 'loaf', 'sourdough', 'baguette', 'wheat', 'rye'],
    'croissant': ['croissant', 'crossaint', 'crescent', 'croissants'],
    'cake': ['cake', 'cakes', 'birthday cake', 'wedding cake', 'cheesecake'],
    'pastry': ['pastry', 'pastries', 'danish', 'turnover', 'cream puff'],
    'cookie': ['cookie', 'cookies', 'biscuit', 'macaron', 'macarons'],
    'muffin': ['muffin', 'muffins', 'cupcake'],
    'donut': ['donut', 'donuts', 'doughnut', 'doughnuts'],
    'price': ['price', 'prices', 'cost', 'how much', 'expensive', 'cheap', 'money'],
    'order': ['order', 'orders', 'buy', 'purchase', 'cart', 'checkout'],
    'delivery': ['delivery', 'deliver', 'shipping', 'send', 'ship'],
    'payment': ['payment', 'pay', 'card', 'cash', 'credit', 'debit'],
    'contact': ['contact', 'reach', 'call', 'phone', 'email', 'talk'],
    'location': ['location', 'address', 'where', 'find', 'place', 'located'],
    'vegan': ['vegan', 'plant-based', 'dairy-free', 'vegetarian'],
    'gluten': ['gluten', 'gluten-free', 'celiac', 'wheat-free'],
    'allergy': ['allergy', 'allergies', 'allergic', 'nut', 'nuts'],
    'custom': ['custom', 'special', 'personalized', 'customized'],
    'birthday': ['birthday', 'birthday cake', 'party'],
    'wedding': ['wedding', 'wedding cake', 'marriage'],
    'discount': ['discount', 'sale', 'promo', 'deal', 'offer', 'cheap'],
    'loyalty': ['loyalty', 'points', 'reward', 'rewards', 'program'],
    'fresh': ['fresh', 'quality', 'organic', 'ingredients'],
    'help': ['help', 'assist', 'support', 'question', 'what can you do'],
    'bye': ['bye', 'goodbye', 'see you', 'later', 'cya'],
    'thanks': ['thanks', 'thank you', 'appreciate', 'grateful']
};

/**
 * Get bot response for a user message
 * @param {string} message - User's message
 * @returns {string} Bot's response
 */
function getBotResponse(message) {
    // Convert to lowercase and trim
    const cleanMessage = message.toLowerCase().trim();
    
    // Check for exact match
    if (CHATBOT_RESPONSES[cleanMessage]) {
        return CHATBOT_RESPONSES[cleanMessage];
    }
    
    // Check keyword matches
    for (const [key, keywords] of Object.entries(CHATBOT_KEYWORDS)) {
        for (const keyword of keywords) {
            if (cleanMessage.includes(keyword)) {
                return CHATBOT_RESPONSES[key];
            }
        }
    }
    
    // Check partial matches
    for (const key of Object.keys(CHATBOT_RESPONSES)) {
        if (cleanMessage.includes(key)) {
            return CHATBOT_RESPONSES[key];
        }
    }
    
    // Default response
    return CHATBOT_RESPONSES['default'];
}

/**
 * Add a message to the chat
 * @param {string} text - Message text
 * @param {string} sender - 'user' or 'bot'
 */
function addMessage(text, sender) {
    const messagesContainer = document.getElementById('chatMessages');
    if (!messagesContainer) return;
    
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    const avatar = sender === 'bot' 
        ? '<i class="fas fa-robot"></i>' 
        : '<i class="fas fa-user"></i>';
    
    // Convert newlines to <br> and URLs to links
    const formattedText = text
        .replace(/\n/g, '<br>')
        .replace(/(https?:\/\/[^\s]+)/g, '<a href="$1" target="_blank">$1</a>');
    
    messageDiv.innerHTML = `
        <div class="message-avatar">
            ${avatar}
        </div>
        <div class="message-content">
            <p>${formattedText}</p>
        </div>
    `;
    
    messagesContainer.appendChild(messageDiv);
    scrollToBottom();
}

/**
 * Scroll chat to bottom
 */
function scrollToBottom() {
    const messagesContainer = document.getElementById('chatMessages');
    if (messagesContainer) {
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }
}

/**
 * Show typing indicator
 */
function showTypingIndicator() {
    const messagesContainer = document.getElementById('chatMessages');
    if (!messagesContainer) return;
    
    const typingDiv = document.createElement('div');
    typingDiv.className = 'message bot-message typing-indicator-container';
    typingDiv.id = 'typingIndicator';
    typingDiv.innerHTML = `
        <div class="message-avatar">
            <i class="fas fa-robot"></i>
        </div>
        <div class="message-content">
            <div class="typing-indicator">
                <span></span>
                <span></span>
                <span></span>
            </div>
        </div>
    `;
    messagesContainer.appendChild(typingDiv);
    scrollToBottom();
}

/**
 * Hide typing indicator
 */
function hideTypingIndicator() {
    const indicator = document.getElementById('typingIndicator');
    if (indicator) {
        indicator.remove();
    }
}

/**
 * Handle sending a message
 * @param {Event} event - Form submit event
 */
function handleSendMessage(event) {
    event.preventDefault();
    
    const input = document.getElementById('messageInput');
    if (!input) return false;
    
    const message = input.value.trim();
    if (!message) return false;
    
    // Add user message
    addMessage(message, 'user');
    input.value = '';
    
    // Show typing indicator
    showTypingIndicator();
    
    // Simulate bot thinking time
    setTimeout(() => {
        hideTypingIndicator();
        const response = getBotResponse(message);
        addMessage(response, 'bot');
    }, 500 + Math.random() * 1000);
    
    return false;
}

/**
 * Send a quick message from suggestions
 * @param {string} message - Predefined message
 */
function sendQuickMessage(message) {
    const input = document.getElementById('messageInput');
    if (input) {
        input.value = message;
        const form = document.getElementById('chatForm');
        if (form) {
            form.dispatchEvent(new Event('submit'));
        }
    }
}

// Initialize chat on page load
document.addEventListener('DOMContentLoaded', function() {
    const chatForm = document.getElementById('chatForm');
    if (chatForm) {
        chatForm.addEventListener('submit', handleSendMessage);
    }
    
    // Focus input on load
    const messageInput = document.getElementById('messageInput');
    if (messageInput) {
        messageInput.focus();
    }
});

// Export functions for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        getBotResponse,
        addMessage,
        CHATBOT_RESPONSES,
        CHATBOT_KEYWORDS
    };
}
