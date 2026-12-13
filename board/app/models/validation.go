package models

import (
	"strings"

	"github.com/tramhq/tram/db"
)

func (p BoardParams) Validate() error      { return required("Board name", p.Name) }
func (p CardParams) Validate() error       { return required("Card title", p.Title) }
func (p MembershipParams) Validate() error { return required("Account", p.AccountID) }
func (p PinParams) Validate() error        { return required("Account", p.AccountID) }

func required(field, value string) error {
	if strings.TrimSpace(value) == "" {
		return db.Invalid(field + " is required.")
	}
	return nil
}
