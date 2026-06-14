# Complete Commission System Analysis - SDI STORE 1

## Executive Summary

The SDI STORE 1 commission system is a multi-tiered, multi-currency financial framework that manages fees and payouts across three main operations: **deposits**, **withdrawals**, and **transfers**. The system uses tiered commissions that vary by amount ranges and currency, with distinct splits between system administrator fees and agent processing fees.

---

## 1. COMMISSION MODELS OVERVIEW

### Core Commission Models

#### `CommissionConfig` (models.py:401)
**Global configuration repository for all commission types**
```
- nom: String identifier (e.g., 'taux_commission_produit')
- valeur: Decimal value
- type: 'pourcentage', 'fixe', or 'variable'
- actif: Boolean (active/inactive)
- ~20+ default configurations managed by CommissionManager
```

**Default Configurations:**
- `taux_commission_produit`: 10% (product commissions)
- `commission_minimum`: 0.30 USD (minimum product commission)
- `base_livraison`: 4 USD (base delivery fee)
- `taux_commission_livraison`: 20% (delivery fee commission)
- `cashback_par_produit_acheteur`: 1 USD per product
- `cashback_par_produit_vendeur`: 1 USD per product
- `prix_par_km`: 1 USD/km (delivery distance)
- `prix_par_kg`: 2 USD/kg (weight-based delivery)
- `prix_par_volume`: 0.50 USD/liter (volume-based delivery)

#### `DepositCommissionConfig` (models.py:1722)
**Currency-specific deposit commission rules**
```
- currency: 'USD', 'HTG', 'DOP', 'EUR'
- commission_type: 'pourcentage' or 'fixe'
- commission_value: Decimal
- min_deposit / max_deposit: Range validation
- is_active: Boolean
```

**Method:** `calculate_commission(amount)`
- If pourcentage: `amount * commission_value / 100`
- If fixe: Returns fixed value

#### `WithdrawalCommissionTier` (models.py:424)
**Tiered withdrawal fee structure**
```
- currency: Default 'HTG'
- min_amount / max_amount: Amount range
- total_fee: Total fees charged
- system_fee: Fee for admin system
- agent_fee: Fee for processing agent
- active: Boolean
```

**Default HTG Tiers (13 levels):**
| Range | Total | System | Agent |
|-------|-------|--------|-------|
| 20-99 | 6 | 4 | 2 |
| 100-249 | 12 | 8 | 4 |
| 250-499 | 15 | 10 | 5 |
| 500-999 | 40 | 28 | 12 |
| 1,000-1,999 | 65 | 45 | 20 |
| 2,000-3,999 | 115 | 80 | 35 |
| 4,000-7,999 | 185 | 125 | 60 |
| 8,000-11,999 | 275 | 185 | 90 |
| 12,000-19,999 | 380 | 250 | 130 |
| 20,000-39,999 | 80 | 60 | 20 |
| 40,000-59,999 | 100 | 75 | 25 |
| 60,000-74,999 | 150 | 120 | 30 |
| 75,000-100,000 | 200 | 150 | 50 |

#### `TransferCommissionTier` (models.py:1458)
**Tiered transfer fee structure (same as withdrawal, different percentages)**
```
- currency: Supports USD, HTG, DOP, EUR
- min_amount / max_amount: Amount range
- total_fee / system_fee / agent_fee: Fee breakdown
- active: Boolean
```

**Default HTG Tiers (13 levels, slightly lower than withdrawal):**
| Range | Total | System | Agent |
|-------|-------|--------|-------|
| 20-99 | 6 | 4 | 2 |
| 100-249 | 8 | 5 | 3 |
| 250-499 | 12 | 8 | 4 |
| 500-999 | 15 | 10 | 5 |
| 1,000-1,999 | 20 | 13 | 7 |
| 2,000-3,999 | 25 | 15 | 10 |
| 4,000-7,999 | 35 | 23 | 12 |
| 8,000-11,999 | 40 | 27 | 13 |
| 12,000-19,999 | 45 | 30 | 15 |
| 20,000-39,999 | 80 | 60 | 20 |
| 40,000-59,999 | 100 | 75 | 25 |
| 60,000-74,999 | 150 | 120 | 30 |
| 75,000-100,000 | 200 | 150 | 50 |

#### `CommissionCategory` (models.py:965)
**User classification for commission eligibility**
```
- slug: 'peuple', 'privilege', 'premiere'
- name: Display name
- description: Category description
- is_active: Boolean
```

**Related:** `UserCommissionCategory` (Many-to-many)
- Maps users to commission categories
- Used for eligibility determination

#### Transaction Storage Models

| Model | Key Fields | Purpose |
|-------|-----------|---------|
| `Transfer` | sender, receiver, amount, fee, system_fee, agent_fee | Stores P2P transfer with fee breakdown |
| `Deposit` | agent, client, amount, commission | Stores agent deposit with commission earned |
| `WithdrawalRequest` | user, amount, fee_total, fee_system, fee_agent | Stores withdrawal with fee breakdown |
| `WithdrawalTransaction` | withdrawal_request, fee_total, fee_system, fee_agent | Detailed withdrawal transaction record |
| `AgentCommission` | agent, deposit, commission_amount, credited | Links agent to deposit commission |
| `AdminCommissionLog` | admin, action_type, target_name, old_value, new_value | Audit log for commission changes |

---

## 2. COMMISSION MANAGER (business_logic.py:173)

**Central orchestration hub for all commission calculations**

### Static Methods

#### Configuration Management
```python
ensure_default_configs()          # Creates 20+ default commission configs
ensure_default_withdrawal_tiers() # Creates HTG withdrawal tiers
ensure_default_transfer_tiers()   # Creates transfer tiers for all currencies
get_config(key)                   # Retrieves config value
get_all_configs()                 # Returns all active configs as dict
```

#### Withdrawal Operations
```python
get_withdrawal_fee_htg(amount)                               # Gets HTG withdrawal fee
get_withdrawal_commission_tier(amount, currency)             # Finds applicable tier
get_withdrawal_commission_breakdown(amount, currency)        # Returns {total, system, agent}
get_withdrawal_fee(amount, currency)                         # Gets total fee
```

**Returns:** `{'total_fee': Decimal, 'system_fee': Decimal, 'agent_fee': Decimal}`

#### Transfer Operations
```python
get_transfer_commission_tier(amount, currency)               # Finds applicable tier
get_transfer_commission_breakdown(amount, currency)          # Returns {total, system, agent}
get_transfer_fee(amount, currency)                           # Gets total fee
get_transfer_commission_tiers(currency='HTG')                # Gets all tiers for currency
```

**Returns:** `{'total_fee': Decimal, 'system_fee': Decimal, 'agent_fee': Decimal}`

#### Order/Product Commission
```python
calcul_commande(prix_produit, distance_km, poids_kg, volume_liters, quantite, category)
```

**Returns:** Complex dictionary including:
- `commission_produit`: Product commission
- `frais_livraison`: Delivery fees
- `commission_livraison`: Delivery commission
- `gain_vendeur`: Seller profit
- `gain_livreur`: Delivery person profit
- `gain_admin`: Admin profit
- `cashback_acheteur`: Buyer cashback
- `cashback_vendeur`: Seller cashback

#### Helper Methods
```python
get_category_commission(category)  # Gets commission rate for product category
calculate_volume_liters(product)   # Converts dimensions to volume
```

---

## 3. COMMISSION FLOWS BY OPERATION

### A. DEPOSIT OPERATION (views_deposit.py)

**Participants:** Agent, Client, Admin (System)

**Flow Diagram:**
```
Agent Initiates Deposit
    ↓
System validates agent, client, amount, currency
    ↓
CommissionRule lookup → DepositCommissionConfig
    ↓
Commission calculated (% or fixed)
    ↓
Admin wallet debited with commission
Agent commission_balance credited
    ↓
Agent wallet debited deposit amount
Client wallet credited deposit amount
    ↓
Transaction records created
```

**Step-by-Step Execution:**

1. **Validation**
   - Agent must be active or admin
   - Client must exist and be active
   - Amount must be within min/max deposit limits
   - Currency must have DepositCommissionConfig

2. **Commission Calculation**
   ```python
   # Priority: Per-agent rule > Global default
   rule = CommissionRule.objects.filter(
       agent=user,
       min_amount__lte=amount,
       max_amount__gte=amount
   ).first()
   
   commission = rule.commission_amount if rule else config.calculate_commission(amount)
   ```

3. **Wallet Updates (Atomic Transaction)**
   ```
   agent_wallet[currency] -= amount
   client_wallet[currency] += amount
   admin_wallet[currency] -= commission
   agent_wallet[commission_field] += commission
   ```

4. **Records Created**
   - `Deposit`: status='confirmed', commission amount stored
   - `AgentCommission`: Links agent to deposit commission
   - `Transaction`: type='deposit' (agent → client)
   - `Transaction`: type='commission' (admin → agent)
   - `TransactionLog`: Audit trail
   - `DepositReceipt`: Receipt number generated

**Example (HTG Deposit):**
```
Deposit Amount: 5,000 HTG
Commission Rate: 5% (from config)
Calculated Commission: 250 HTG

Wallet Changes:
- Agent: -5,000 HTG (principal balance)
- Client: +5,000 HTG
- Admin: -250 HTG
- Agent commission_balance: +250 HTG
```

**Key Difference:** Commission is **paid upfront by admin**, not deducted from deposit

---

### B. WITHDRAWAL OPERATION (views_agent_withdrawal.py)

**Participants:** User, Processing Agent, Admin (System)

**Flow Diagram:**
```
User Requests Withdrawal
    ↓
Agent processes request
    ↓
CommissionManager.get_withdrawal_commission_breakdown()
    ↓
Tier determined (amount + currency)
    ↓
Commission split: system_fee | agent_fee
    ↓
User balance debited: amount + total_fee
System + Agent commission_balance credited
    ↓
WithdrawalRequest + WithdrawalTransaction created
```

**Step-by-Step Execution:**

1. **Validation**
   - User must have sufficient balance (amount + fees)
   - Amount must be >= 5 USD minimum
   - Currency must be valid

2. **Commission Lookup**
   ```python
   breakdown = CommissionManager.get_withdrawal_commission_breakdown(amount, currency)
   # Returns: {'total_fee': X, 'system_fee': Y, 'agent_fee': Z}
   ```

3. **Wallet Updates (Atomic Transaction)**
   ```
   user_wallet[currency_field] -= (amount + total_fee)
   admin_wallet[commission_field] += system_fee
   agent_wallet[commission_field] += agent_fee
   ```

4. **Records Created**
   - `WithdrawalRequest`: Fee breakdown stored
   - `WithdrawalTransaction`: Fee detail record
   - `Transaction`: type='withdrawal_system_commission'
   - `Transaction`: type='withdrawal_agent_commission'

**Example (HTG Withdrawal 750 HTG):**
```
Withdrawal Amount: 750 HTG
Applicable Tier: 500-999 HTG
Total Fee: 40 HTG (3 system, 28 agent... wait that doesn't match)

Actually for 500-999:
Total Fee: 40 HTG
System Fee: 28 HTG
Agent Fee: 12 HTG

Wallet Changes:
- User commission_balance_htg: -790 HTG (750 + 40)
- Admin commission_balance_htg: +28 HTG
- Agent commission_balance_htg: +12 HTG

User receives: 750 HTG (fees kept by system)
```

**Key Difference:** User is **charged the full fee**, split to system/agent

---

### C. TRANSFER OPERATION (views.py:transfer_funds)

**Participants:** Sender, Receiver, System Admin, Processing Agent (optional)

**Flow Diagram:**
```
User Initiates Transfer
    ↓
System validates sender, receiver, amount, currency
    ↓
CommissionManager.get_transfer_commission_breakdown()
    ↓
Tier determined (amount + currency)
    ↓
Commission split: system_fee | agent_fee
    ↓
Sender debited: amount + total_fee
Receiver credited: amount only
System + Agent commission_balance credited
    ↓
Transfer + TransferReceipt + TransferLog created
```

**Step-by-Step Execution:**

1. **Validation**
   - Sender account not blocked
   - Sender has transfer enabled
   - Sender balance sufficient (amount + fees)
   - Recipient not same as sender

2. **Commission Lookup**
   ```python
   breakdown = CommissionManager.get_transfer_commission_breakdown(amount, currency)
   # Returns: {'total_fee': X, 'system_fee': Y, 'agent_fee': Z}
   ```

3. **Wallet Updates (Atomic Transaction)**
   ```
   sender_wallet[field] -= (amount + total_fee)
   receiver_wallet[field] += amount  # Note: fees NOT deducted from receiver
   system_wallet[commission_field] += system_fee
   if sender.is_agent:
       sender_wallet[commission_field] += agent_fee
   else:
       system_wallet[commission_field] += agent_fee
   ```

4. **Records Created**
   - `Transfer`: Fee breakdown stored
   - `Transaction`: type='transfer'
   - `TransferReceipt`: For sender, receiver, admin, agent (if applicable)
   - `TransferLog`: Action history
   - `TransferNotification`: Notifications to all parties

**Example (USD Transfer 100 USD):**
```
Transfer Amount: 100 USD
Currency: USD (uses HTG tier converted to USD)
Applicable Tier: 100-249 HTG equivalent
System Fee (estimated): ~0.5 USD
Agent Fee (estimated): ~0.3 USD

Wallet Changes:
- Sender balance_usd: -100.8 USD (100 + ~0.8 fee)
- Receiver balance_usd: +100 USD
- Admin commission_balance_usd: +~0.5 USD
- Agent commission_balance_usd: +~0.3 USD (if is_agent)

Receiver gets full 100 USD (no fee impact)
```

**Key Difference:** Receiver receives **full amount**, sender pays **entire fee**

---

## 4. ADMIN VS AGENT COMMISSION - KEY DIFFERENCES

### ADMIN COMMISSION

**Source:** System administrator wallet
**When Earned:**
- Paid from admin account to facilitate deposits
- Accumulated from withdrawal system fees
- Accumulated from transfer system fees
- Generated from product sales

**Characteristics:**
- Always available to debit (validates balance before operations)
- Used as cash reserve for operational expenses
- Accumulated from all transaction fees
- Distributed via commission distribution pool
- Tracked in `commission_balance_*` fields of admin wallet

**Wallet Fields:**
- `commission_balance_usd`
- `commission_balance_htg`
- `commission_balance_peso` (DOP)
- `commission_balance_eur`

### AGENT COMMISSION

**Source:** Earned from facilitation activities
**When Earned:**
1. **Deposit Facilitation:** DepositCommissionConfig or CommissionRule amount
   - Per-agent rules allow customization: `CommissionRule` table
   - Can vary by amount range

2. **Withdrawal Processing:** `agent_fee` from WithdrawalCommissionTier
   - Only if agent processes the withdrawal

3. **Transfer Processing:** `agent_fee` from TransferCommissionTier
   - Only if sender is marked as `is_agent`

**Characteristics:**
- Accumulated in agent's commission_balance fields
- Can be customized per-agent for deposits via `CommissionRule`
- Tiered: varies by transaction amount
- Reflects actual commission earned, not a reserve pool
- Agent pays nothing upfront (commission added to balance)

**Commission Rule Model:**
```python
class CommissionRule:
    agent: ForeignKey(User)
    min_amount / max_amount: Decimal
    commission_amount: Decimal
    # Allows per-agent override of deposit commission
```

---

## 5. COMMISSION CALCULATION EXAMPLES

### Example 1: HTG Deposit (5,000 HTG)

**Scenario:** Agent deposits 5,000 HTG to client
**Config:** DepositCommissionConfig for HTG = 5% (pourcentage)

**Calculation:**
```
Commission = 5,000 * 5% = 250 HTG
Required Amount = 5,000 HTG
Fee = 0 (Commission paid separately by admin)
```

**Balances (Before):**
- Admin: 10,000 HTG
- Agent: 2,000 HTG
- Client: 500 HTG

**Balances (After):**
- Admin: 9,750 HTG (paid 250 commission)
- Agent: 1,750 HTG + 250 commission_balance (deposit cost - amount)
- Client: 5,500 HTG (received deposit)

**Wallet Fields Updated:**
```
Admin: balance_htg -= 250
Agent: balance_htg -= 5,000 ; commission_balance_htg += 250
Client: balance_htg += 5,000
```

---

### Example 2: HTG Withdrawal (750 HTG)

**Scenario:** Agent processes withdrawal of 750 HTG
**Applicable Tier:** 500-999 HTG (total_fee=40, system_fee=28, agent_fee=12)

**Calculation:**
```
Withdrawal Amount: 750 HTG
Total Fee: 40 HTG
Total Deduction: 790 HTG
System Fee: 28 HTG → Admin
Agent Fee: 12 HTG → Processing Agent
```

**Balances (Before):**
- User: 1,000 commission_balance_htg
- Admin: 500 commission_balance_htg
- Agent: 300 commission_balance_htg

**Balances (After):**
- User: 210 commission_balance_htg (1,000 - 790)
- Admin: 528 commission_balance_htg (500 + 28)
- Agent: 312 commission_balance_htg (300 + 12)

**Wallet Fields Updated:**
```
User: commission_balance_htg -= 790
Admin: commission_balance_htg += 28
Agent: commission_balance_htg += 12
```

---

### Example 3: USD Transfer (100 USD)

**Scenario:** User transfers 100 USD to recipient
**Applicable Tier:** ~100-249 equivalent (converted from HTG)
**Estimated Total Fee:** ~0.8 USD

**Calculation:**
```
Transfer Amount: 100 USD
Estimated Total Fee: 0.8 USD
System Fee: ~0.5 USD
Agent Fee: ~0.3 USD (if sender is agent)

Total Deduction from Sender: 100.8 USD
Amount to Receiver: 100 USD (NO FEES DEDUCTED)
```

**Balances (Before):**
- Sender: 500 balance_usd
- Receiver: 100 balance_usd
- Admin: 1,000 commission_balance_usd

**Balances (After):**
- Sender: 399.2 balance_usd (500 - 100.8)
- Receiver: 200 balance_usd (100 + 100)
- Admin: 1,000.5 commission_balance_usd (1,000 + 0.5)

**Wallet Fields Updated:**
```
Sender: balance_usd -= 100.8
Receiver: balance_usd += 100
Admin: commission_balance_usd += 0.5
Agent (if is_agent): commission_balance_usd += 0.3
```

---

### Example 4: Product Order Commission

**Scenario:** User buys product for 100 USD, 20 km delivery, 2 kg weight

**Calculation:**
```python
commission_produit = 100 * 10% = 10 USD (>= 0.30 min) ✓
frais_livraison = 4 + (20 * 1) + (2 * 2) = 28 USD
commission_livraison = 28 * 20% = 5.60 USD
cashback_acheteur = 1 USD (per product)
cashback_vendeur = 1 USD (per product)
cashback_total = 2 USD

gain_vendeur = 100 - 10 + 1 = 91 USD
gain_livreur = 28 - 5.60 = 22.40 USD
gain_admin = 10 + 5.60 - 2 = 13.60 USD
```

**Total Accounting:**
- Vendor receives: 91 USD
- Delivery person receives: 22.40 USD
- Admin receives: 13.60 USD
- Buyer cashback: 1 USD
- Seller cashback: 1 USD
- **Total: 91 + 22.40 + 13.60 + 1 + 1 = 129 USD**

---

## 6. WHERE COMMISSIONS ARE STORED

### Transaction Commission Fields

| Model | Fields | Access Pattern |
|-------|--------|-----------------|
| `Deposit` | `commission` | deposit.commission |
| `Transfer` | `fee`, `system_fee`, `agent_fee` | transfer.fee, transfer.system_fee, transfer.agent_fee |
| `WithdrawalRequest` | `fee_total`, `fee_system`, `fee_agent` | withdrawal.fee_total, etc. |
| `WithdrawalTransaction` | `fee_total`, `fee_system`, `fee_agent` | withdrawal_tx.fee_total, etc. |
| `AgentCommission` | `commission_amount` | agent_commission.commission_amount |

### Wallet Commission Balances

| Field | Purpose | Updated By |
|-------|---------|-----------|
| `commission_balance_usd` | USD commissions earned | Deposits, Withdrawals, Transfers |
| `commission_balance_htg` | HTG commissions earned | Deposits, Withdrawals, Transfers |
| `commission_balance_peso` | DOP commissions earned | Withdrawals, Transfers |
| `commission_balance_eur` | EUR commissions earned | Withdrawals, Transfers |

### Audit & Logging

| Model | Purpose | Access |
|-------|---------|--------|
| `AdminCommissionLog` | Changes to commission tiers | admin → action_type → details |
| `TransactionLog` | All transaction history | actor → transaction_type |
| `TransferLog` | Transfer action history | transfer → action |
| `SecurityLog` | Security-related actions | user → action |

---

## 7. COMMISSION MANAGEMENT VIEWS & PERMISSIONS

### Admin Views (views_commission.py)

| View | Purpose | Permission Required |
|------|---------|-------------------|
| `manage_agent_commissions` | View agent commissions, manage rules | `commission.view` |
| `manage_withdrawal_commissions` | Edit withdrawal tiers | `commission.edit` |
| `commission_peuple_configuration` | Configure Peuple commission category | `commission.edit` |
| `distribute_commission_pool` | Distribute accumulated commissions | `commission.create` |
| `grant_commission_permission` | Assign commission rights | `commission.create` |
| `edit_deposit_commission_config` | Modify deposit commission settings | `commission.edit` |
| `edit_agent_commission_rule` | Customize agent deposit commission | `commission.edit` |
| `add_agent_commission_rule` | Create new agent commission rule | `commission.create` |

### Permission System

```
- add_commission_rule
- view_commission_rule
- edit_commission_rule
- delete_commission_rule
- view_commission
- edit_commission
- create_commission
- delete_commission
```

---

## 8. MULTI-CURRENCY SUPPORT

### Currency Configuration

**Supported Currencies:**
- USD (US Dollar)
- HTG (Haitian Gourde)
- DOP (Dominican Peso)
- EUR (Euro)

### Commission Tier Conversion

**For non-HTG currencies:**
1. Default HTG tiers are created
2. Converted to each currency using `convert_currency()` utility
3. Decimal precision maintained

**Wallet Fields:**
- Each currency has separate balance and commission_balance fields
- Field naming: `balance_{currency}`, `commission_balance_{currency.lower()}`

### Currency Normalization

```python
def normalize_currency(currency):
    """Standardizes currency codes"""
    # Ensures consistent handling across system
```

---

## 9. IMPORTANT IMPLEMENTATION DETAILS

### Atomic Transactions
All multi-step operations use `transaction.atomic()` to ensure consistency:
```python
with db_transaction.atomic():
    # All wallet updates happen together
    # All records created together
    # All succeed or all rollback
```

### Commission Precision
```python
from decimal import Decimal

# All amounts use Decimal for financial precision
amount = Decimal('1000.00')
commission = (amount * Decimal('0.05')).quantize(Decimal('0.01'))
```

### Admin Wallet Access
```python
from .business_logic import get_system_admin_wallet

admin_wallet = get_system_admin_wallet()
# Returns the system administrator wallet instance
```

### Commission Breakdown Pattern
All commission lookups return consistent structure:
```python
{
    'total_fee': Decimal('40.00'),
    'system_fee': Decimal('28.00'),
    'agent_fee': Decimal('12.00')
}
```

### Fee Deduction Patterns

| Operation | Who Pays Fee | How |
|-----------|------------|-----|
| Deposit | Admin | Commission deducted from admin, added to agent |
| Withdrawal | User | Fee deducted from user balance, split to admin+agent |
| Transfer | Sender | Fee deducted from sender, receiver gets full amount |

---

## 10. COMMISSION DISTRIBUTION STRATEGY

### Revenue Split Model

**Deposit Operation:**
```
Admin Revenue: 0 (pays commission, gains client balance)
Agent Revenue: 100% of configured commission
Client Benefit: Full deposit amount received
```

**Withdrawal Operation:**
```
System Revenue: system_fee (from commission_balance)
Agent Revenue: agent_fee (from commission_balance)
User Cost: total_fee deducted from balance
```

**Transfer Operation:**
```
System Revenue: system_fee (from commission_balance)
Agent Revenue: agent_fee IF is_agent (from commission_balance)
Sender Cost: total_fee deducted from balance
Receiver Benefit: Full amount received (no cost)
```

### Distribution Pool

**System uses two-tier distribution:**
1. **Admin Share:** Percentage kept by system
2. **Distribution Pool:** Percentage distributed to users

Configured via:
- `commission_admin_share`: Percentage for admin
- `commission_distribution_share`: Percentage for pool

---

## 11. COMPLETE FLOW DIAGRAM

```
┌─────────────────────────────────────────────────────────────┐
│                    COMMISSION SYSTEM                         │
│                                                              │
│  ┌─────────────────┬──────────────────┬─────────────────┐  │
│  │  DEPOSIT        │  WITHDRAWAL      │  TRANSFER       │  │
│  │  Operation      │  Operation       │  Operation      │  │
│  └────────┬────────┴────────┬─────────┴────────┬────────┘  │
│           │                 │                  │             │
│           ├─→ CommissionManager                │             │
│           │   ├─ get_withdrawal_commission     │             │
│           │   ├─ get_transfer_commission       │             │
│           │   └─ ensure_default_tiers()        │             │
│           │                                    │             │
│           ├─→ DepositCommissionConfig ◄────────┤             │
│           │   (currency-specific)              │             │
│           │                                    │             │
│           ├─→ WithdrawalCommissionTier ◄──────┤             │
│           │   (amount range based)             │             │
│           │                                    │             │
│           └─→ TransferCommissionTier ◄────────┘             │
│               (amount range based)                           │
│                                                              │
│  ┌─────────────────────────────────────────────────────────┐│
│  │            WALLET UPDATES (ATOMIC)                      ││
│  ├─────────────────┬──────────────────┬─────────────────┤│
│  │  DEPOSIT        │  WITHDRAWAL      │  TRANSFER       ││
│  │                 │                  │                 ││
│  │ Agent: -amount  │ User: -(amt+fee) │ Sender: -(amt)  ││
│  │ Client: +amount │ Admin: +sys_fee  │ Receiver: +amt  ││
│  │ Admin: -comm    │ Agent: +age_fee  │ Admin: +sys_fee ││
│  │ Agent: +comm    │                  │ Agent: +age_fee ││
│  └────────────────┴──────────────────┴─────────────────┘│
│                                                             │
│  ┌─────────────────────────────────────────────────────────┐│
│  │         RECORDS CREATED (AUDIT TRAIL)                  ││
│  ├─────────────────┬──────────────────┬─────────────────┤│
│  │  DEPOSIT        │  WITHDRAWAL      │  TRANSFER       ││
│  │                 │                  │                 ││
│  │ Deposit         │ WithdrawalRequest│ Transfer        ││
│  │ AgentCommission │ WithdrawalTx      │ TransferReceipt ││
│  │ Transaction(2x) │ Transaction(2x)   │ TransferLog     ││
│  │ TransactionLog  │                  │ Notification    ││
│  │ DepositReceipt  │                  │                 ││
│  └────────────────┴──────────────────┴─────────────────┘│
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 12. CONFIGURATION QUICK REFERENCE

### Default Commission Percentages

| Type | Value | Applies To |
|------|-------|-----------|
| Product Commission | 10% | Marketplace product sales |
| Delivery Commission | 20% | Delivery fees |
| Withdrawal (HTG) | Tiered | 20-100,000 HTG |
| Transfer (HTG) | Tiered | 20-100,000 HTG |
| Deposit | Config | Per-currency (USD, HTG, etc.) |

### Fee Structure Summary

**Deposits:**
- Commission: % or fixed amount (per currency)
- Paid by: Admin upfront
- Received by: Agent

**Withdrawals:**
- Fee: Tiered by amount
- System: 70% of fee (fixed split)
- Agent: 30% of fee (fixed split)
- Paid by: User (deducted from balance)

**Transfers:**
- Fee: Tiered by amount
- System: 60-70% of fee (varies by tier)
- Agent: 30-40% of fee (varies by tier)
- Paid by: Sender (deducted from balance)
- Received by: Full amount (no fee deduction)

---

## 13. KEY TAKEAWAYS

1. **Three-Tier System:** Deposits (facilitation), Withdrawals (processing), Transfers (facilitation)

2. **Admin vs Agent Roles:**
   - Admin: Reserves capital for deposit facilitation, receives system fees
   - Agent: Processes transactions, earns facilitation fees

3. **Tiered Structure:**
   - Withdrawal and Transfer use amount-based tiers
   - Deposits use currency-specific configurations
   - Higher amounts = higher fees (both total and splits)

4. **Multi-Currency Support:**
   - 4 currencies (USD, HTG, DOP, EUR)
   - Separate commission tiers for each
   - Conversion applied for non-HTG currencies

5. **Fee Deduction Patterns:**
   - Deposits: Admin pays, Agent earns
   - Withdrawals: User pays, System+Agent earn
   - Transfers: Sender pays, System+Agent earn, Receiver unaffected

6. **Comprehensive Auditing:**
   - Every transaction creates detailed records
   - Commission changes logged with admin, action, values
   - Receipt system for transparency

7. **Atomic Operations:**
   - All multi-step updates are transactional
   - Success or total rollback (no partial states)
   - Database-level consistency guaranteed

8. **Permission-Based Management:**
   - Fine-grained permission system
   - Separate permissions for view/create/edit/delete
   - Role-based access control enforced
