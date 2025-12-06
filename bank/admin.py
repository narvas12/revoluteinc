from django.contrib import admin
from .models import (
    CreditTransaction,
    CustomUser,
    DebitTransaction,
    UserSecurityInfo,
    PaymentMethod,
    Wallet,
    DomesticTransfer,
    WireTransfer,
    VirtualCard,
    VirtualCardFunding,
    Loan,
    WithdrawalTransaction,
)


@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('email', 'first_name', 'last_name', 'phone_number', 'occupation', 'gender')
    search_fields = ('email', 'first_name', 'last_name', 'phone_number')
    list_filter = ('occupation', 'gender', 'is_active', 'is_staff')
    ordering = ('email',)


@admin.register(UserSecurityInfo)
class UserSecurityInfoAdmin(admin.ModelAdmin):
    list_display = ('user', 'social_security_number', 'date_of_birth')
    search_fields = ('user__email', 'social_security_number')


@admin.register(PaymentMethod)
class PaymentMethodAdmin(admin.ModelAdmin):
    list_display = ('currency', 'network', 'wallet_address')
    search_fields = ('currency', 'wallet_address')
    list_filter = ('currency', 'network')


@admin.register(Wallet)
class WalletAdmin(admin.ModelAdmin):
    list_display = ('user', 'account_number', 'balance', 'currency')
    search_fields = ('user__email', 'account_number')
    list_filter = ('currency',)


@admin.register(DomesticTransfer)
class DomesticTransferAdmin(admin.ModelAdmin):
    list_display = ('user', 'beneficiary_account_name', 'amount', 'bank_name')
    search_fields = ('user__email', 'beneficiary_account_name', 'bank_name')
    list_filter = ('account_type',)


@admin.register(WireTransfer)
class WireTransferAdmin(admin.ModelAdmin):
    list_display = ('user', 'beneficiary_account_name', 'amount', 'bank_name', 'select_country', 'account_type')
    search_fields = ('user__email', 'beneficiary_account_name', 'bank_name')
    list_filter = ('account_type', 'select_country')


@admin.register(VirtualCard)
class VirtualCardAdmin(admin.ModelAdmin):
    list_display = ('user', 'card_number', 'expiry_date', 'card_provider')
    search_fields = ('user__email', 'card_number')
    list_filter = ('card_provider',)


@admin.register(VirtualCardFunding)
class VirtualCardFundingAdmin(admin.ModelAdmin):
    list_display = ('wallet', 'virtual_card', 'amount', 'funded_at')
    search_fields = ('wallet__user__email', 'virtual_card__card_number')
    list_filter = ('funded_at',)


@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ('borrower_name', 'loan_amount', 'interest_rate', 'loan_term_years', 'purpose', 'loan_date', 'due_date')
    search_fields = ('borrower_name', 'purpose')
    list_filter = ('purpose', 'loan_date', 'due_date')


@admin.register(WithdrawalTransaction)
class WithdrawalTransactionAdmin(admin.ModelAdmin):
    list_display = ('user', 'crypto_type', 'amount', 'wallet_address', 'transaction_date', 'status')
    search_fields = ('user__email', 'wallet_address')
    list_filter = ('crypto_type', 'status', 'transaction_date')



@admin.register(CreditTransaction)
class CreditTransactionAdmin(admin.ModelAdmin):
    list_display = ('user', 'amount', 'transaction_date')


@admin.register(DebitTransaction)
class DebitTransactionAdmin(admin.ModelAdmin):
    list_display = ['user', 'amount', 'status', 'transaction_date']
