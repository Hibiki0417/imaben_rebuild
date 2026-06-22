from django.db import models

# Create your models here.
class Shop(models.Model):

    OPENING_STATUS = (
        ('open', '営業中'),
        ('closed', '本日休み'),
        ('preparing','準備中')
    )

    STOCK_STATUS = (
        ('available', '在庫あり'),
        ('low', '残り少ない'),
        ('sold_out','売り切れ')
    )

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    address = models.CharField(max_length=200, blank=True)

    opening_status = models.CharField(max_length=20, choices=OPENING_STATUS, default='preparing')
    stock_status = models.CharField(max_length=20, choices=STOCK_STATUS, default='available')

    today_menu = models.TextField(max_length=1000, blank=True)
    special_notice_enabled = models.BooleanField(default=False)  #今だけ情報掲載ON/OFF
    special_notice = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)