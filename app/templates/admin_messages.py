from typing import Any



def get_lot_text(data:dict[str:Any])->str:
    lot_text = f"""
    <b>НОВЫЙ АУКЦИОН!</b>
    
     <b>Автомобиль:</b> {data['name']}
    
    <b>Описание:</b>
    {data['description']}
    
     <b>Стартовая цена:</b> {data['start_price']} ₽
     <b>Минимальный шаг:</b> {data['step_bet']} ₽
    
     <b>Аукцион проводится до:</b> {data['end_data']}
    
    #аукцион #авто #{data['name'].replace(' ', '_')}
    """
    return lot_text