from django.shortcuts import render, redirect
import random


places = ["Փիլոսնոց", "Կենտրոնական", "Իռաի Կռուգ",
        "Բձեքի Կռուգ", "Բոնուսի Դեմ", "Արծրունի Ապտեկա",
        "Մռուի Հայաթ", "Սադ", "Առաջին Դպրոց",
        "Երկրորդ Դպրոց", "Պոեզդի Գծեր", "Սիթիի դեմ",
        "Ավիատոմսեր", "24/7", "Տռասի Մոյկա",
        "Կարմիր Ակումբ", "Գործարան (կրպակի գծինը)", "Կոնվերսի Դեմ", 
        "Իռաի Դեմի Սկամեյկեք", "Հյուրանոց", "Արսենի Ֆոտո", 
        "Ստանցյաի Ճամփա", "Արմիկի Բուտկա", "Գարաժներ (1-ին դպրոց)", 
        "Լիդերի Դեմ", "Կրպակի Դեմ", "Փոշտի Հետև", "Քաղաքապետարան",
        "Թազա Պառկովկա", "Միկռո", "Դոմիկներ", "Պոլիկլինիկա", 
        "Սպորտ Կոմպլեքս", "Կոմպլեքսի Խաչմերուկ", "Եկեղեցու Հայաթ",
        "Եկեղեցու Ճամփա", "Երաժշտականի Ճամփա", "Հանրակացարան", "RudAr-ի Դեմ"]



# Create your views here.

def game_view(request, gamer_count, spy_count, timer):
    gamer_count = int(gamer_count)
    spy_count = int(spy_count)

    # 1. Initialize the game only if 'game_list' doesn't exist
    if 'game_list' not in request.session:
        the_place = random.choice(places)
        
        
        player_list = [the_place] * (gamer_count - spy_count)
        for _ in range(spy_count):
            player_list.insert(random.randint(0, len(player_list)), "Լրտես")
            
        
        request.session['game_list'] = player_list
        request.session['list_index'] = 0
        request.session['is_visible'] = False
        # IMPORTANT: Force Django to save the session
        request.session.modified = True

    # 2. Safety Retrieval
    player_list = request.session.get('game_list')
    
   
    if player_list is None:
        return redirect('welcome') 

    if request.method == 'POST':
        is_visible = request.session.get('is_visible', False)
        
        if not is_visible:
            # User clicked "See"
            request.session['is_visible'] = True
        else:
            # User clicked "Hide" -> Move to next player
            request.session['is_visible'] = False
            request.session['list_index'] += 1
            
        request.session.modified = True

        # 3. Check if we finished the list
        if request.session['list_index'] >= len(player_list):
            del request.session['game_list']
            del request.session['list_index']
            del request.session['is_visible']
            return redirect('timer', timer)

    # Current state for the template
    current_index = request.session.get('list_index', 0)
    
    context = {
        "item": player_list[current_index],
        "is_visible": request.session.get('is_visible'),
        "player_num": current_index + 1,
        "is_last": current_index == len(player_list) - 1,
        "timer": timer
    }
    
    return render(request, "game.html", context)




    


def timer_view(request, timer):
    return render(request, "timer.html", {"kayf":timer})



def welcome_view(request):
    if request.method == 'POST':
        gamer_count = request.POST['players']
        spy_count = request.POST['spies']
        timer = request.POST['timer']

        return redirect('roles', gamer_count, spy_count, timer)
    else:
        return render(request, "welcome.html")
    

