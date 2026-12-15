class CreateMemberships < ActiveRecord::Migration[8.1]
  def change
    create_table :memberships do |t|
      t.references :board, null: false, foreign_key: true
      t.references :user, null: false, foreign_key: true
      t.boolean :manager, null: false, default: false

      t.timestamps
    end
    add_index :memberships, [ :user_id, :board_id ], unique: true
  end
end
